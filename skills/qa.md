# /qa — QA 测试工作流

## 概述

使用浏览器自动化测试你的应用，发现 bug，修复它们，并为每个修复生成回归测试。

对应 gstack `/qa`。

---

## 工作流

```
1. 导航到页面
2. 执行用户流程（交互）
3. 验证结果（snapshot diff, console, screenshot）
4. 发现 bug → 修复 → 回归测试
5. 重复直到完成
```

---

## 使用方式

### 1. 启动 QA

```
/qa https://your-staging-url.com
```

### 2. 基本流程

```bash
# 导航到测试页面
browse goto https://staging.example.com

# 快照获取基准
browse snapshot -i

# 执行用户操作
browse click @e3
browse fill @e4 "test data"
browse click @e5

# 验证结果
browse snapshot -D  # diff 查看变化
browse is visible ".success-message"  # 断言
browse console --errors  # 检查 JS 错误
```

### 3. 找到 Bug

```bash
# 发现问题，截图
browse screenshot /tmp/bug-found.png

# 记录 bug
# "在结账流程中，点击提交后出现 'undefined' 错误"
```

### 4. 修复并验证

```bash
# 修复代码后
browse click @e5  # 重新触发

# 验证修复
browse screenshot /tmp/bug-fixed.png
browse is visible ".success-message"  # 应该通过
```

### 5. 生成回归测试

为每个修复生成测试用例：

```
test('checkout flow: submit shows success', async ({ page }) => {
  await page.goto('https://staging.example.com');
  await page.click('@e3');
  await page.fill('@e4', 'test data');
  await page.click('@e5');
  await expect(page.locator('.success-message')).toBeVisible();
});
```

---

## QA 方法论

### 1. 先快照，再操作
先运行 `browse snapshot -i` 了解页面结构，再进行交互。

### 2. 用 Diff 验证变化
```
snapshot -D  # 差分模式
click @e3
snapshot -D  # 查看点击后发生了什么
```

### 3. Console 查错
JS 错误通常不在 UI 上显示，要用 `browse console --errors` 查。

### 4. 截图留证
每个 bug 都要截图，修复后对比截图验证。

---

## 测试场景

### 登录流程
```bash
browse goto https://app.example.com/login
browse snapshot -i
browse fill @e2 test@example.com
browse fill @e3 password123
browse click @e4
browse is visible .dashboard
```

### 表单验证
```bash
browse goto https://app.example.com/form
browse click @e10  # submit empty
browse snapshot -D  # 应该看到错误消息出现
browse is visible .error-message
```

### 响应式测试
```bash
browse goto https://app.example.com
browse responsive /tmp/responsive  # mobile/tablet/desktop 三截图
```

---

*对应 gstack qa skill，2026-03-22 迁移*
