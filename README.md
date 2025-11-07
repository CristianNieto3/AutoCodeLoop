# AutoCodeLoop

AutoCodeLoop is a small, local multi-agent coding workflow built with Python, Autogen, and Ollama. It demonstrates how to coordinate multiple agents (Spec, Coder, Fixer) to generate code, run tests, and iterate until tests pass.

## Quickstart

Prerequisites
- Python 3.10+
- (Optional) Docker or WSL2 for sandboxed execution

Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt  # add dependencies as they are defined
```

Run (stubbed workflow)

```bash
python AutoCodeLoop/main.py
```

At first the project contains stubs for agents and utilities so you can run a deterministic, safe demo before enabling real model calls.

## Project layout

- `AutoCodeLoop/main.py` - Orchestrates the SpecAgent → CoderAgent → Runner → FixerAgent loop.
- `agents/` - Agent implementations (SpecAgent, CoderAgent, FixerAgent).
- `utils/runner.py` - Runs generated Python files/tests in a subprocess and captures results.
- `utils/file_utils.py` - Simple helpers to read/write files inside `workdir/`.
- `workdir/` - Output directory where generated code, specs, and logs are saved.

## Design & workflow

1. SpecAgent produces a specification and test plan for a requested task.
2. CoderAgent generates `solution.py` and corresponding test(s).
3. Runner executes the tests (preferably via `pytest` or `python -m unittest`) and returns structured results.
4. If tests fail, FixerAgent is called to patch the code and the Runner re-runs tests until success or a max attempt limit.

## Safety & reliability notes

- Do not execute untrusted code without isolation. For local development, prefer running the tests in Docker or WSL2. If Docker is available, add a containerized runner.
- Always run generated code with timeouts and resource limits. Capture stdout/stderr and write logs into `workdir/` for later debugging.
- Validate generated code before execution (AST parsing, basic linting) to catch obvious syntax errors.
- Store raw prompts and model responses in the run folder so you can audit and iterate on prompts.

## Learning while building (tips)

- Start with deterministic stubs: author fixed outputs for SpecAgent/CoderAgent so the full pipeline can be tested end‑to‑end without the model.
- Iterate on prompts: change one instruction at a time and save the results to `workdir/` to see the effect.
- Add unit tests that mock the model client so agents can be tested offline and in CI.

## Next steps (starter tickets)

1. Implement `utils/file_utils.py` with `write_file` and `read_file` and tests.
2. Implement `utils/runner.py` to run Python files safely and return structured results.
3. Add a SpecAgent and CoderAgent stubs and wire `main.py` to run the stubbed loop.
4. Replace stubs with model-backed agents and add prompt/versioning logs.

## Is this resume-worthy?

Yes — with a clear README, tests, and a short demo, this project can showcase system design, automation, safe execution, and LLM orchestration. Emphasize what you implemented (runner, agent orchestration, safety measures) and include a short GIF or recorded demo of the loop running successfully.

---

If you want, I can now implement `utils/file_utils.py` and add a small unit test for it as the next ticket.