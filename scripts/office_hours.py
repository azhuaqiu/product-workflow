#!/usr/bin/env python3
"""
Office Hours — 问题澄清工作流
对应 gstack /office-hours

核心：重新定义问题，在写代码之前先搞清楚真正要解决的是什么

流程：
1. 挖掘痛苦的具体例子
2. 重新定义问题
3. 挑战前提
4. 生成实施方案
5. 推荐最小可行方案
"""

from dataclasses import dataclass, field
from typing import List, Optional
import json
from pathlib import Path

@dataclass
class OfficeHoursSession:
    user_name: str = ""
    project: str = ""
    pain_points: List[str] = field(default_factory=list)
    concrete_examples: List[str] = field(default_factory=list)
    hidden_needs: List[str] = field(default_factory=list)
    challenged_premises: List[str] = field(default_factory=list)
    implementation_approaches: List[dict] = field(default_factory=list)
    recommendation: str = ""
    design_doc: str = ""

def run_office_hours(problem_description: str) -> OfficeHoursSession:
    """
    运行 office hours 流程
    
    问题描述：用户用自然语言描述的问题
    返回：包含完整分析结果的 session
    """
    session = OfficeHoursSession()
    
    # Phase 1: 收集具体例子
    session.pain_points = _extract_pain_points(problem_description)
    
    # Phase 2: 重新定义问题
    session.project, session.hidden_needs = _reframe_problem(problem_description)
    
    # Phase 3: 挑战前提
    session.challenged_premises = _challenge_premises(problem_description)
    
    # Phase 4: 生成实施方案
    session.implementation_approaches = _generate_approaches(session.project)
    
    # Phase 5: 推荐
    session.recommendation = _make_recommendation(session.implementation_approaches)
    
    # Phase 6: 生成设计文档
    session.design_doc = _generate_design_doc(session)
    
    return session

def _extract_pain_points(problem: str) -> List[str]:
    """从问题描述中提取痛点"""
    # 简化版：直接返回用户描述的痛点
    # 实际应该通过追问收集具体例子
    return [problem]

def _reframe_problem(problem: str) -> tuple[str, List[str]]:
    """
    重新定义问题
    返回：(reframed_project, hidden_needs)
    """
    # 这是核心 AI 能力部分，应该由 LLM 来做
    # 这里的代码是框架，实际逻辑在 SKILL.md 的 prompt 里
    reframed = f"你实际上在构建的是一个: {problem}"
    hidden_needs = [
        "（需要通过追问提取）",
        "（需要通过追问提取）",
        "（需要通过追问提取）"
    ]
    return reframed, hidden_needs

def _challenge_premises(problem: str) -> List[str]:
    """
    挑战问题前提
    返回：被挑战的前提列表
    """
    # 同上，实际由 LLM 执行
    return [
        "前提1: （需要通过追问确定）",
        "前提2: （需要通过追问确定）"
    ]

def _generate_approaches(project: str) -> List[dict]:
    """
    生成 3 个实施方案（从小到大）
    每个方案包含：名称、描述、effort_human、effort_cc
    """
    return [
        {
            "name": "最小可行方案",
            "description": "明天就能发的最小wedge",
            "effort_human": "2小时",
            "effort_cc": "15分钟",
            "scope": "只解决核心痛点"
        },
        {
            "name": "完整方案",
            "description": "完整功能，但跳过高级特性",
            "effort_human": "1天",
            "effort_cc": "1小时",
            "scope": "覆盖80%场景"
        },
        {
            "name": "完整+高级特性",
            "description": "完整功能+所有高级特性",
            "effort_human": "1周",
            "effort_cc": "4小时",
            "scope": "100%覆盖"
        }
    ]

def _make_recommendation(approaches: List[dict]) -> str:
    """
    推荐：选择最小可行方案
    理由：先从真实用户使用中学习
    """
    return """RECOMMENDATION: 选择「最小可行方案」

理由：先发出去，从真实使用中学习。完整愿景是一个3个月的项目——从一个真正能用的每日简报开始。

完整愿景不是从明天开始，是从最小可行开始。"""

def _generate_design_doc(session: OfficeHoursSession) -> str:
    """生成设计文档（供后续 skill 使用）"""
    return f"""# 设计文档

## 项目
{session.project}

## 隐藏需求
{chr(10).join(f'- {n}' for n in session.hidden_needs)}

## 被挑战的前提
{chr(10).join(f'- {p}' for p in session.challenged_premises)}

## 推荐方案
{session.recommendation}

## 实施方案
{json.dumps(session.implementation_approaches, indent=2, ensure_ascii=False)}
"""

def save_session(session: OfficeHoursSession, path: str = None):
    """保存 session 到文件"""
    if path is None:
        path = Path.home() / ".openclaw" / "product-workflow" / "sessions" / f"office-hours-{session.project[:20]}.md"
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, "w") as f:
        f.write(f"# Office Hours Session\n\n")
        f.write(f"**项目**: {session.project}\n\n")
        f.write(f"## 隐藏需求\n")
        for n in session.hidden_needs:
            f.write(f"- {n}\n")
        f.write(f"\n## 被挑战的前提\n")
        for p in session.challenged_premises:
            f.write(f"- {p}\n")
        f.write(f"\n## 推荐方案\n")
        f.write(session.recommendation)
        f.write(f"\n\n## 设计文档\n")
        f.write(session.design_doc)
    
    return path

if __name__ == "__main__":
    # 测试
    session = run_office_hours("我想做一个每日简报 app")
    print("=== Office Hours Result ===")
    print(f"Project: {session.project}")
    print(f"Hidden Needs: {session.hidden_needs}")
    print(f"Recommendation: {session.recommendation}")
    print(f"\nDesign Doc:\n{session.design_doc}")
