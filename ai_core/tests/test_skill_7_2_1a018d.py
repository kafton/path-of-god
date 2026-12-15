"""
Auto-test for skill_7_2_1a018d
"""

from ai_core.skills import skill_7_2_1a018d as skill

def test_skill_7_2_1a018d_basic():
    assert skill.run(0) == ((0 + 9) * 9)
    assert isinstance(skill.run(1), int)
