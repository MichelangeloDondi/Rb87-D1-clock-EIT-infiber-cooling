"""The self-test of core/level_scheme.py: one test per rule of the level schemes."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import level_scheme

sys.exit(0 if level_scheme.selftest() else 1)
