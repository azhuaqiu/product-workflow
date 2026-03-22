# Product Workflow

产品执行工作流系统 —— 把「虚拟工程团队」的方法论迁移到 OpenClaw。

## 概述

Product Workflow 将 gstack（YC CEO Garry Tan 的 AI 开发工作流）的核心方法论迁移到 OpenClaw，解决「决策之后怎么落地」的问题。

与 Six Advisors（战略层）配合使用，形成完整的「决策→执行」闭环。

## 核心模块

| 模块 | 功能 |
|------|------|
| **/office-hours** | 动手之前先把问题定义清楚，追问具体痛苦 |
| **/plan-ceo-review** | 从 CEO 视角评审方案，问「这是不是一个值得做的方向」 |
| **/qa** | 用浏览器自动化做端到端测试 |
| **/retro** | 结构化复盘：做得好的、可改进的、下次怎么做 |

## 核心特点

- **执行层工具**：解决「怎么落地」，Six Advisors 解决「该不该做」
- **串联使用**：可与 Six Advisors 无缝衔接
- **浏览器自动化**：基于 OpenClaw browser tool 实现
- **方法论驱动**：来自 gstack，久经验证

## 触发方式

```
请执行产品工作流
```

示例：
- 「请帮我做问题澄清，我想做一个客户管理功能」
- 「请帮我做产品方向评审」
- 「请帮我们做季度复盘」

## 与 Six Advisors 的关系

```
Six Advisors（战略层）          Product Workflow（执行层）
       ↓                              ↓
「该不该做」              →      「怎么落地」
```

串联示例：
```
克克：「请六顾问帮我分析，要不要跟进这个客户」
      ↓
Six Advisors 做战略层讨论
      ↓
克克：「分析完了，接下来怎么执行？」
      ↓
Product Workflow 提供执行路径
```

## 模块详解

### /office-hours

在动手之前先把问题定义清楚：
- 追问具体痛苦是什么
- 挑战前提假设
- 生成实施方案（小/中/大）

### /plan-ceo-review

从 CEO 视角评审方案：
- 四种模式：Expansion / Selective Expansion / Hold Scope / Reduction
- 10-star product 分析
- 风险评估

### /qa

用浏览器自动化做端到端测试：
- 导航到页面
- 执行用户流程
- 验证结果
- 发现 bug → 修复 → 回归测试

### /retro

结构化复盘：
- 做得好的：哪些决策有效？
- 可改进的：哪些假设被证明是错的？
- 下次行动：最重要的 3 件事

## 安装

将 `product-workflow/` 目录放入 OpenClaw 的 skills 目录即可。

## 设计参考

灵感来源：gstack by Garry Tan (YC CEO)

- gstack 原项目：https://github.com/garrytan/gstack
- 迁移日期：2026-03-22

---

*决策层 + 执行层，缺一不可。*
