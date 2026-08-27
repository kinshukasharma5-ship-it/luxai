"""
Luxury Fashion AI — entry point.
Run:   python main.py
"""
import sys
import os

# Ensure the project root is on the path when running as a script
sys.path.insert(0, os.path.dirname(__file__))

from ui.chat import run

if __name__ == "__main__":
    run()
