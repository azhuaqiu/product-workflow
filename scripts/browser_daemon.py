#!/usr/bin/env python3
"""
Browser Daemon — 模拟 gstack 的持久化浏览器
使用 OpenClaw browser tool 作为底层
"""

import json
import uuid
import subprocess
from pathlib import Path

DAEMON_STATE_FILE = Path.home() / ".openclaw" / "browser_daemon" / "state.json"

class BrowserDaemon:
    """
    模拟 gstack 的浏览器 daemon：
    - 持久化浏览器状态（cookies, tabs, session）
    - Ref 系统（@e1, @e2 元素引用）
    - ~100ms/命令
    """
    
    def __init__(self):
        self.state = {
            "session_id": str(uuid.uuid4()),
            "cookies": {},
            "tabs": {},
            "current_tab": "main",
            "refs": {},  # ref_id -> {role, name, selector}
            "last_snapshot": None
        }
        self._ensure_state_dir()
    
    def _ensure_state_dir(self):
        DAEMON_STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    def save_state(self):
        with open(DAEMON_STATE_FILE, "w") as f:
            json.dump(self.state, f, indent=2)
    
    @classmethod
    def load_state(cls):
        if DAEMON_STATE_FILE.exists():
            with open(DAEMON_STATE_FILE) as f:
                data = json.load(f)
            daemon = cls()
            daemon.state = data
            return daemon
        return cls()
    
    def clear_refs(self):
        """导航后清除 refs（gstack 行为）"""
        self.state["refs"] = {}
        self.save_state()
    
    def assign_refs(self, elements):
        """
        分配 @e1, @e2, ... 引用
        elements: accessibility tree elements
        """
        refs = {}
        for i, elem in enumerate(elements):
            ref_id = f"e{i+1}"
            refs[ref_id] = {
                "role": elem.get("role", ""),
                "name": elem.get("name", ""),
                "selector": elem.get("selector", "")
            }
        self.state["refs"] = refs
        self.save_state()
        return refs
    
    def get_ref(self, ref_id):
        return self.state["refs"].get(ref_id)

def get_daemon():
    return BrowserDaemon.load_state()

def snapshot():
    """返回带 @ref 的 accessibility tree"""
    daemon = get_daemon()
    return daemon.state.get("last_snapshot"), daemon.state.get("refs", {})

def save_snapshot(tree, refs):
    daemon = get_daemon()
    daemon.state["last_snapshot"] = tree
    daemon.assign_refs(refs)
    daemon.save_state()

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    
    if cmd == "status":
        daemon = get_daemon()
        print(json.dumps({
            "session_id": daemon.state["session_id"],
            "refs_count": len(daemon.state["refs"]),
            "tabs": list(daemon.state["tabs"].keys())
        }, indent=2))
    
    elif cmd == "clear-refs":
        daemon = get_daemon()
        daemon.clear_refs()
        print("Refs cleared")
    
    else:
        print(f"Unknown command: {cmd}")
