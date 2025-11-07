"""
AutoCodeLoop main.py
Purpose: coordinate three agents (Spec, Coder, Fixer) using one Ollama model.
"""

import os
from utils.runner import run_python_file
from utils.file_utils import write_file, read_file
from agents.spec_agent import SpecAgent
from agents.coder_agent import CoderAgent
from agents.fixer_agent import FixerAgent

# ---------------------------------
# CONFIG
# ---------------------------------
OLLAMA_MODEL = "deepseek-coder-v2:16b"  # change if you want
WORKDIR = "workdir"
MAX_FIX_ATTEMPTS = 2

os.makedirs(WORKDIR, exist_ok=True)

# ---------------------------------
# MAIN LOOP
# ---------------------------------
def main():


