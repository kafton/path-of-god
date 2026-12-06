"""
Auto-test for skill_7_0_0dbaf7
"""

from ai_core.skills import skill_7_0_0dbaf7 as skill

def test_skill_7_0_0dbaf7_basic():
    assert skill.run(0) == ((0 + 7) * 7)
    assert isinstance(skill.run(1), int)
