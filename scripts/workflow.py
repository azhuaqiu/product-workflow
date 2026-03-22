#!/usr/bin/env python3
"""
Product Workflow — 工作流调度脚本

负责协调 Think → Plan → Build → Review → Ship → Reflect 各阶段
"""

def run_think(problem_description):
    """
    Phase 1: Think（问题澄清）
    
    对应 gstack /office-hours
    - 重新定义问题
    - 挖掘隐藏需求
    - 挑战前提
    - 生成实施方案
    """
    pass

def run_plan(approved_problem):
    """
    Phase 2: Plan（方案评审）
    
    对应 gstack /plan-ceo-review
    - 扩展性评估
    - 10-star product 分析
    - 护城河评估（可调用 Six Advisors）
    - 执行风险（可调用 Six Advisors）
    """
    pass

def run_review(approved_plan):
    """
    Phase 3: Review（技术评审）
    
    对应 gstack /plan-eng-review
    - 架构评审
    - 数据流
    - 边界情况
    """
    pass

def run_ship():
    """
    Phase 4: Ship（交付检查）
    
    对应 gstack /ship + /document-release
    - 功能完整性
    - 边界情况
    - 文档更新
    - 回归测试
    """
    pass

def run_reflect():
    """
    Phase 5: Reflect（复盘）
    
    对应 gstack /retro
    - 做得好
    - 可改进
    - 下次行动
    """
    pass

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: workflow.py <phase> [problem]")
        print("Phases: think, plan, review, ship, reflect")
        sys.exit(1)
    
    phase = sys.argv[1]
    if phase == "think":
        problem = sys.argv[2] if len(sys.argv) > 2 else ""
        run_think(problem)
    elif phase == "plan":
        run_plan("")
    elif phase == "review":
        run_review("")
    elif phase == "ship":
        run_ship()
    elif phase == "reflect":
        run_reflect()
    else:
        print(f"Unknown phase: {phase}")
