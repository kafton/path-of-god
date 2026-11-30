"""
Auto-test for skill_7_0_80782d
"""

from ai_core.skills import skill_7_0_80782d as skill

def test_skill_7_0_80782d_basic():
    assert skill.run(0) == ((0 + 7) * 7)
    assert isinstance(skill.run(1), int)
