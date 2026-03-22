#!/usr/bin/env python3
"""
Ref Manager — gstack 风格的元素引用系统

将 Playwright accessibility snapshot 解析为 @e1, @e2 等引用
支持：
- role + name 定位（getByRole）
- 备用 cursor-interactive refs（@c1, @c2）
- staleness 检测
"""

import json
import re

class RefManager:
    # 保留关键字（不用于 ref）
    RESERVED = {"e", "c"}  # ref 前缀
    
    def __init__(self):
        self.e_refs = {}  # @e1 -> {role, name, locator_hint}
        self.c_refs = {}  # @c1 -> {role, name, locator_hint}
        self.ref_counter = {"e": 0, "c": 0}
    
    def parse_accessibility_tree(self, tree):
        """
        解析 accessibility tree，分配 @e refs
        tree: Playwright accessibility.snapshot() 输出
        returns: @e refs dict
        """
        self.e_refs = {}
        self.e_refs = self._walk_tree(tree)
        return self.e_refs
    
    def _walk_tree(self, node, depth=0):
        refs = {}
        
        role = node.get("role", "")
        name = node.get("name", "")
        
        # 跳过空节点
        if not role:
            return refs
        
        # 跳过纯结构节点（无交互性）
        if role in ("doc", "main", "region", "article") and not name:
            for child in node.get("children", []):
                refs.update(self._walk_tree(child, depth+1))
            return refs
        
        # 分配 @e ref（可交互元素）
        if self._is_interactive(role):
            self.ref_counter["e"] += 1
            ref_id = f"e{self.ref_counter['e']}"
            refs[ref_id] = {
                "role": role,
                "name": name,
                "depth": depth,
                "locator": self._build_locator(role, name)
            }
        
        # 递归处理子节点
        for child in node.get("children", []):
            refs.update(self._walk_tree(child, depth+1))
        
        return refs
    
    def parse_cursor_interactive(self, tree):
        """
        解析 cursor-interactive 元素（@c refs）
        查找：cursor:pointer, onclick, tabindex 等
        """
        self.c_refs = {}
        self._walk_cursor_interactive(tree)
        return self.c_refs
    
    def _walk_cursor_interactive(self, node):
        """查找带 cursor-interactive 的元素"""
        # 检查当前节点
        if self._has_cursor_interactive(node):
            self.ref_counter["c"] += 1
            ref_id = f"c{self.ref_counter['c']}"
            self.c_refs[ref_id] = {
                "role": node.get("role", ""),
                "name": node.get("name", ""),
                "locator": f"//{node.get('role', '*')}[@onclick or @tabindex]"
            }
        
        # 递归
        for child in node.get("children", []):
            self._walk_cursor_interactive(child)
    
    def _is_interactive(self, role):
        """判断是否是可交互元素"""
        INTERACTIVE_ROLES = {
            "button", "checkbox", "combobox", "link", "menuitem",
            "menuitemcheckbox", "menuitemradio", "option", "radio",
            "searchbox", "spinbutton", "switch", "textbox", "treeitem",
            "tab", "listbox", "slider", "input"
        }
        return role.lower() in INTERACTIVE_ROLES
    
    def _has_cursor_interactive(self, node):
        """检查是否有 cursor-interactive 特征"""
        # 这个需要结合 CSS/HTML 属性判断
        # 简化：检查 tabindex 或 onclick
        attrs = node.get("attributes", {})
        return bool(attrs.get("tabindex")) or bool(attrs.get("onclick"))
    
    def _build_locator(self, role, name):
        """构建 Playwright locator"""
        role_lower = role.lower()
        
        if role_lower == "link":
            return f'getByRole(AriaRole.LINK, {{name: "{name}"}})'
        elif role_lower == "button":
            return f'getByRole(AriaRole.BUTTON, {{name: "{name}"}})'
        elif role_lower == "textbox":
            return f'getByRole(AriaRole.TEXTBOX, {{name: "{name}"}})'
        elif role_lower == "checkbox":
            return f'getByRole(AriaRole.CHECKBOX, {{name: "{name}"}})'
        elif role_lower == "heading":
            return f'getByRole(AriaRole.HEADING, {{level: 1}})' if "h1" in name.lower() else f'getByRole(AriaRole.HEADING, {{name: "{name}"}})'
        else:
            return f'getByRole(AriaRole.{role_upper(role)}, {{name: "{name}"}})'
    
    def resolve_ref(self, ref_id):
        """
        解析 ref，返回 locator 字符串
        ref_id: "e3" 或 "c2"
        raises: RefStaleError if ref not found
        """
        prefix = ref_id[0].lower()
        num = int(ref_id[1:])
        
        refs = self.e_refs if prefix == "e" else self.c_refs
        
        if ref_id not in refs:
            raise RefStaleError(f"Ref @{ref_id} is stale — element no longer exists")
        
        return refs[ref_id]
    
    def format_for_display(self):
        """格式化 refs 用于 display"""
        lines = []
        for ref_id in sorted(self.e_refs.keys(), key=lambda x: int(x[1:])):
            entry = self.e_refs[ref_id]
            lines.append(f"  @{ref_id} [{entry['role']}] {entry['name']}")
        
        for ref_id in sorted(self.c_refs.keys(), key=lambda x: int(x[1:])):
            entry = self.c_refs[ref_id]
            lines.append(f"  @{ref_id} [{entry['role']}] {entry['name']} (cursor-interactive)")
        
        return "\n".join(lines) if lines else "  (no refs)"

class RefStaleError(Exception):
    """Ref 已失效（页面已导航）"""
    pass

if __name__ == "__main__":
    import sys
    print("Ref Manager loaded")
    print("Usage: import from other scripts")
