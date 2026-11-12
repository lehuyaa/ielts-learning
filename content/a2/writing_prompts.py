"""A2 writing prompts (spec §2.4: 8-12 sentences, 80-120 words; email,
message or short story with a frame). Filled week by week (Tasks D14-D17,
D22-D25); lesson_kit adds each prompt to the lesson named by "lesson".
"""
import importlib.util
import os

_A1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1", "writing_prompts.py")
_spec = importlib.util.spec_from_file_location("a1_writing_prompts", _A1)
_a1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_a1)

PROMPTS = {}


def writing_activity(key, required=False):
    """A WRITING activity for one A2 prompt (same format as A1)."""
    return _a1.writing_activity(key, required, PROMPTS)
