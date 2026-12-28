"""
Auto-test for skill_7_1_15e7bd
"""

from ai_core.skills import skill_7_1_15e7bd as skill

def test_skill_7_1_15e7bd_basic():
    assert skill.run(0) == ((0 + 8) * 8)
    assert isinstance(skill.run(1), int)
