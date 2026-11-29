"""
Auto-generated skill: skill_7_0_af1b0d
Level: 7
Generated: 2026-11-29T02:55:24.375850Z
Description: Auto-generated skill skill_7_0_af1b0d (Level: 7) - optimizer heuristic
"""

def info():
    return {"name": "skill_7_0_af1b0d", "level": 7, "desc": "Auto-generated skill skill_7_0_af1b0d (Level: 7) - optimizer heuristic"}

def run(x: int) -> int:
    # deterministic scoring function
    return max(0, (x + 7) * 7)
