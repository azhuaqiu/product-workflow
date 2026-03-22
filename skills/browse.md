# /browse — 浏览器控制

## 概述

使用 OpenClaw browser tool 实现的持久化浏览器。

对应 gstack 的 `/browse`，但使用 OpenClaw 原生 browser tool。

---

## 工作原理

```
Browser Tool (Playwright)
       ↓
  browser snapshot
       ↓
  Ref Manager (@e1, @e2)
       ↓
  返回带引用的 accessibility tree
```

---

## 命令参考

### 导航
| 命令 | 说明 |
|------|------|
| `browse goto <url>` | 导航到 URL |
| `browse back` | 后退 |
| `browse forward` | 前进 |
| `browse reload` | 刷新 |
| `browse url` | 当前 URL |

### 读取
| 命令 | 说明 |
|------|------|
| `browse snapshot` | 带 @ref 的 accessibility tree |
| `browse snapshot -i` | 仅可交互元素 |
| `browse snapshot -C` | 含 cursor-interactive 元素 |
| `browse snapshot -a -o <path>` | 带标注的截图 |
| `browse text` | 页面文本 |
| `browse links` | 所有链接 |
| `browse html` | 页面 HTML |

### 交互
| 命令 | 说明 |
|------|------|
| `browse click @e3` | 点击元素 |
| `browse fill @e4 <text>` | 填写输入 |
| `browse hover @e1` | 悬停 |
| `browse press <key>` | 按键 |
| `browse select @e5 <value>` | 选择下拉选项 |

### 截图
| 命令 | 说明 |
|------|------|
| `browse screenshot` | 全页截图 |
| `browse screenshot @e3` | 元素截图 |
| `browse responsive` | 响应式截图（mobile/tablet/desktop） |

### 状态检查
| 命令 | 说明 |
|------|------|
| `browse is visible .modal` | 元素可见 |
| `browse is enabled #btn` | 元素可用 |
| `browse console` | 控制台日志 |
| `browse cookies` | Cookies |

---

## Ref 系统

`browse snapshot` 返回带 @ref 的 accessibility tree：

```
  @e1 [heading] "Welcome"
  @e2 [textbox] "Email"
  @e3 [button] "Submit"
  @e4 [link] "Forgot password"
```

使用 `@ref` 进行交互：
```
browse click @e3      # 点击 Submit
browse fill @e2 test@example.com  # 填写 Email
```

---

## 使用示例

### 测试登录流程

```bash
# 1. 导航到登录页
browse goto https://app.example.com/login

# 2. 查看可交互元素
browse snapshot -i

# 3. 填写表单
browse fill @e2 test@example.com
browse fill @e3 password123
browse click @e4

# 4. 验证结果
browse snapshot -D  # diff vs 上次
browse is visible .dashboard  # 验证 dashboard 出现
browse screenshot  # 截图
```

### QA 测试流程

```bash
# 1. 导航
browse goto https://staging.example.com

# 2. 端到端流程
browse snapshot -i
browse click @e3
browse fill @e4 item
browse click @e5

# 3. 验证
browse console  # 检查 JS 错误
browse screenshot
```

---

## 与 gstack /browse 的区别

| 功能 | gstack | OpenClaw |
|------|--------|-----------|
| 持久化 | Bun daemon + CDP | browser tool（每次调用独立启动） |
| Ref 系统 | @e1, @e2, @c1, @c2 | 自己实现 Ref Manager |
| Cookie | macOS Keychain | browser tool cookie |
| 速度 | ~100ms | 取决于 browser tool |

---

*对应 gstack browse skill，2026-03-22 迁移*
