#  AutoCodeLoop Project Context

This project is called **AutoCodeLoop**, built with Python, Autogen, and Ollama.

##  Goal
Create a local multi-agent coding workflow that:
1. Accepts a user’s coding prompt (e.g., “Write a function to check if a number is prime”).
2. Generates a **specification** and **test plan** (SpecAgent).
3. Generates **Python code** implementing the spec (CoderAgent).
4. **Runs** the generated code and tests locally.
5. If any tests fail, a **FixerAgent** automatically patches the code until all tests pass or a max number of attempts is reached.

##  Architecture

- **SpecAgent**: Creates spec and test plan.  
- **CoderAgent**: Writes `solution.py` containing the function and test code.  
- **FixerAgent**: Reads failed test output and rewrites the code.  
- **Runner**: Executes `solution.py` and reports results.

All agents use the same Ollama model (initially `deepseek-coder-v2:16b`).

##  Tech Stack
- Python 3.10+
- Autogen (pyautogen)
- Ollama (local LLM interface)
- subprocess for code execution
- Windows OS, 7800 XT GPU, 32GB RAM



## 💡 Notes for Copilot
- Maintain clean, modular code.
- All generated files go in `workdir/`.
- Functions should log or print progress at each step.
- Avoid unnecessary dependencies.
- Future: allow swapping models for different agents.


