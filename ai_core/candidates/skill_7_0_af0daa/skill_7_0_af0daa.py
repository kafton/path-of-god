"""
Auto-generated skill: skill_7_0_af0daa
Level: 7
Generated: 2026-12-26T02:09:01.731769Z
Description: Auto-generated skill skill_7_0_af0daa (Level: 7) - optimizer heuristic
"""

def info():
    return {"name": "skill_7_0_af0daa", "level": 7, "desc": "Auto-generated skill skill_7_0_af0daa (Level: 7) - optimizer heuristic"}

def run(x: int) -> int:
    # deterministic scoring function
    return max(0, (x + 7) * 7)
