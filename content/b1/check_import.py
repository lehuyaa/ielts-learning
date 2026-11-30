"""Checks that every B1 bundle is imported and every B1 audio file exists.

Same tool as content/a1/check_import.py (run from this folder):
    python3 check_import.py --email you@example.com
"""
import os
import runpy

runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1", "check_import.py"), run_name="__main__")
