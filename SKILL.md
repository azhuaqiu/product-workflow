# Product Workflow — Gstack 方法论完整迁移版

## 概述

**Product Workflow** 是将 gstack（Garrett Tan 的 AI 开发工作流）的核心方法论完整迁移到 OpenClaw 的 Skill。

**与 Six Advisors 的关系**：独立存在，可相互调用。

---

## 架构

```
product-workflow/
├── SKILL.md                        ← 本文件
├── scripts/
│   ├── workflow.py               ← 工作流调度器
│   ├── browser_daemon.py         ← 持久化浏览器状态
│   ├── ref_manager.py            ← @ref 元素引用系统
│   ├── office_hours.py           ← 问题澄清流程
│   ├── plan_ceo_review.py        ← CEO 视角评审
│   ├── retro.py                  ← 复盘流程
│   └── qa.py                    ← QA 测试
├── skills/
│   ├── browse.md                ← /browse 浏览器控制
│   ├── qa.md                    ← /qa 测试工作流
│   ├── office-hours.md           ← /office-hours
│   ├── plan-ceo-review.md       ← /plan-ceo-review
│   └── retro.md                 ← /retro
└── docs/
    └── ethos.md                 ← Builder 原则
```

---

## 触发词

| Skill | 触发词 | 说明 |
|-------|--------|------|
| 主入口 | 「请执行产品工作流」 | 进入完整工作流 |
| /browse | 「/browse」 | 浏览器控制 |
| /qa | 「/qa <url>」 | QA 测试 |
| /office-hours | 「/office-hours」 | 问题澄清 |
| /plan-ceo-review | 「/plan-ceo-review」 | 产品评审 |
| /retro | 「/retro」 | 复盘 |

---

## 完整工作流

```
Think ────────────────────────────────────────────────────→

  /office-hours
  问题澄清
  「我要做什么产品？」→ 搞清楚真正要解决的是什么

      ↓

Plan ────────────────────────────────────────────────────→

  /plan-ceo-review
  CEO 视角评审
  「值得做吗？」→ 10-star product 分析 + 模式判断

      ↓

Build ───────────────────────────────────────────────────→

  写代码
  （由 OpenClaw agent 执行）

      ↓

Review ──────────────────────────────────────────────────→

  /browse + /qa
  浏览器测试
  「能用吗？」→ 功能验证 + bug 修复 + 回归测试

      ↓

Ship ────────────────────────────────────────────────────→

  交付
  - 功能完整性检查
  - 文档更新
  - 部署验证

      ↓

Reflect ──────────────────────────────────────────────────→

  /retro
  复盘
  「学到了什么？」→ 做得好的 + 可改进的 + 下次行动
```

---

## Skill 详解

### /browse — 浏览器控制

使用 OpenClaw browser tool 实现：

```bash
browse goto https://app.example.com
browse snapshot -i      # 获取带 @ref 的元素树
browse click @e3       # 点击元素
browse fill @e4 text   # 填写输入
browse screenshot      # 截图
browse console --errors # 控制台错误
```

**Ref 系统**：`@e1`, `@e2` 等对应 accessibility tree 中的可交互元素。

### /qa — QA 测试

端到端测试工作流：

```bash
/qa https://staging.example.com

# 1. 导航到页面
browse goto https://staging.example.com

# 2. 执行用户流程
browse snapshot -i
browse click @e3
browse fill @e4 "test"
browse click @e5

# 3. 验证
browse snapshot -D
browse is visible ".success"
browse console --errors

# 4. 修复 bug
# [修复代码]

# 5. 验证修复
browse click @e5
browse screenshot
```

### /office-hours — 问题澄清

在写代码之前搞清楚真正的问题：

```bash
/office-hours

# AI 会追问：
# - 具体痛苦是什么？有没有真实例子？
# - 尝试过什么方案？为什么不满意？
# - 这个问题多长时间出现一次？

# 输出：重新定义的问题 + 隐藏需求 + 实施方案
```

### /plan-ceo-review — CEO 评审

读取 `/office-hours` 的输出，从 CEO/Founder 视角评审：

```bash
/plan-ceo-review

# 评审维度：
# - 模式：Expansion / Selective Expansion / Hold Scope / Reduction
# - 10-star product：用户真正想要的是什么？
# - 护城河分析（可结合 Six Advisors 巴菲特视角）
# - 风险评估
```

### /retro — 复盘

结构化复盘：

```bash
/retro

# 复盘维度：
# - ✅ 做得好的
# - ⚠️ 可改进的
# - 🎯 下次行动
```

---

## 与 Six Advisors 的调用关系

| 场景 | 调用 |
|------|------|
| Product Workflow 需要商业判断 | → Six Advisors（巴菲特护城河/德鲁克价值/马斯克执行） |
| Six Advisors 需要执行指导 | → Product Workflow |

**调用方式**：
- 在对话中说「请六顾问分析」→ 触发 Six Advisors
- 在对话中说「/office-hours」→ 触发本 Skill
- 在对话中说「/plan-ceo-review」→ 触发评审

---

## Builder 原则（来自 gstack ETHOS.md）

### 1. 煮沸湖泊（Boil the Lake）

AI 让完整实现的边际成本趋近于零。完整实现比走捷径只多花几分钟时——选择完整实现。

| 任务类型 | 人类团队 | AI 辅助 | 压缩比 |
|----------|----------|---------|--------|
| 样板代码 | 2天 | 15分钟 | ~100x |
| 测试编写 | 1天 | 15分钟 | ~50x |
| 功能实现 | 1周 | 30分钟 | ~30x |
| Bug修复+回归测试 | 4小时 | 15分钟 | ~20x |

### 2. 建造前先搜索（Search Before Building）

三层知识：
- **Layer 1**：经过验证的方法
- **Layer 2**：新而流行的方法
- **Layer 3**：第一性原理

---

## 设计参考

- **gstack 原项目**: https://github.com/garrytan/gstack
- **gstack 作者**: Garrett Tan（YC President & CEO）
- **迁移日期**: 2026-03-22

---

## 状态

✅ 核心框架完成
- ✅ Browser daemon + Ref 系统
- ✅ /browse 浏览器控制
- ✅ /qa QA 测试
- ✅ /office-hours 问题澄清
- ✅ /plan-ceo-review CEO 评审
- ✅ /retro 复盘
- ✅ Builder 原则

---

*Product Workflow for OpenClaw — Gstack 方法论迁移版*
