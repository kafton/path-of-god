"""
Auto-test for skill_7_1_03217f
"""

from ai_core.skills import skill_7_1_03217f as skill

def test_skill_7_1_03217f_basic():
    assert skill.run(0) == ((0 + 8) * 8)
    assert isinstance(skill.run(1), int)
