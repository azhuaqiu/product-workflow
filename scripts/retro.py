#!/usr/bin/env python3
"""
Retro — 团队复盘工作流
对应 gstack /retro

复盘维度：
1. 做得好：哪些决策有效？
2. 可改进：哪些假设被证明是错的？
3. 下次怎么做

输出：结构化复盘报告
"""

from dataclasses import dataclass
from typing import List
from datetime import datetime

@dataclass
class RetroSession:
    period: str = ""  # e.g. "2026-03-15 to 2026-03-22"
    what_went_well: List[str] = None
    what_could_improve: List[str] = None
    action_items: List[str] = None
    shipping_streak: int = 0
    test_health: str = ""
    highlights: List[str] = None
    
    def __post_init__(self):
        if self.what_went_well is None:
            self.what_went_well = []
        if self.what_could_improve is None:
            self.what_could_improve = []
        if self.action_items is None:
            self.action_items = []
        if self.highlights is None:
            self.highlights = []

def run_retro(period: str = None) -> RetroSession:
    """
    运行复盘
    
    period: 复盘周期，e.g. "last week"
    """
    if period is None:
        period = datetime.now().strftime("%Y-%m-%d")
    
    session = RetroSession(
        period=period,
        shipping_streak=0,
        test_health="需要检查"
    )
    return session

def format_retro_report(session: RetroSession) -> str:
    """格式化复盘报告"""
    return f"""# 复盘报告 — {session.period}

## ✅ 做得好
{chr(10).join(f'- {item}' for item in session.what_went_well)}

## ⚠️ 可改进
{chr(10).join(f'- {item}' for item in session.what_could_improve)}

## 🎯 下次行动
{chr(10).join(f'- {item}' for item in session.action_items)}

---

## 统计
- Shipping Streak: {session.shipping_streak} 天
- Test Health: {session.test_health}
- Highlights: {', '.join(session.highlights) if session.highlights else 'N/A'}
"""

def save_retro(session: RetroSession, path: str = None):
    """保存复盘报告"""
    if path is None:
        path = Path.home() / ".openclaw" / "product-workflow" / "retros" / f"retro-{session.period}.md"
    
    from pathlib import Path
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, "w") as f:
        f.write(format_retro_report(session))
    
    return path

if __name__ == "__main__":
    session = run_retro("2026-03-15 to 2026-03-22")
    session.what_went_well = ["决策A有效", "团队协作好"]
    session.what_could_improve = ["计划不够详细"]
    session.action_items = ["下次更详细规划"]
    session.shipping_streak = 5
    session.test_health = "85% coverage"
    
    print(format_retro_report(session))
