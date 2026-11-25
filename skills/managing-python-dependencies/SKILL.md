---
name: managing-python-dependencies
description: "Python virtual environment and dependency management skill enforcing uv, Poetry, or project venvs over global pip installs. Use when creating Python projects, adding packages, resolving ImportError/ModuleNotFoundError, or running Python scripts on Windows/POSIX. Do NOT use for Node/npm packages or non-Python toolchains."
license: Apache-2.0
metadata:
  version: v3.1
  publisher: google
---

# Python Dependency Management Rule

> [!CAUTION]
> Before installing ANY Python package, detect the project's existing lockfile/manager and install inside an isolated project environment (`uv`, `poetry`, or `.venv`), never globally.

## 1. Windows vs POSIX Python Invocation Rules
- **Windows:** Run `python` (or `py -3`), **never `python3`** (which triggers the Microsoft Store stub exit `9009` when `WindowsApps\python3.exe` intercepts it).
- **Invoke `.venv` executables directly** (`.\.venv\Scripts\python.exe`, `.\.venv\Scripts\pytest.exe`) rather than sourcing `Activate.ps1`, which avoids PowerShell `ExecutionPolicy` blocks.
- **`uv` Fallback on Windows:** If `uv` is not yet on the current shell's `PATH`, invoke **`python -m uv`** (or run standalone PEP 723 scripts via `python -m uv run --script tool.py`).

## 2. When to Probe (Reactive, One Composite Command)
Do NOT probe installed Python libraries upfront before writing code; only check when resolving `ImportError` / `ModuleNotFoundError` or when asked to install/bootstrap dependencies. Combine environment + package + lockfile detection into ONE command:

```powershell
# Windows PowerShell composite probe:
python -c "import sys, pathlib, importlib.util; print('Python', sys.version.split()[0], sys.executable); print('locks:', [f for f in ('uv.lock','poetry.lock','Pipfile.lock','requirements.txt','pyproject.toml') if pathlib.Path(f).exists()]); print([(p, bool(importlib.util.find_spec(p))) for p in ('openpyxl','pypdf','pytest')])"
```
*(In Jupyter notebooks, use `%pip install` inside notebook cells rather than shell commands.)*

## 3. Dependency Manager Priority Order
Inspect lockfiles and use whichever manager the repository already committed:
1. **`uv.lock` or `[tool.uv]` in `pyproject.toml`** -> `uv add <pkg>` (or `uv sync --locked`; fallback: `python -m uv ...`).
2. **`[tool.poetry]` in `pyproject.toml`** -> `poetry add <pkg>` / `poetry install`.
3. **`Pipfile`** -> `pipenv install <pkg>`.
4. **`environment.yml`** -> `conda env create -f environment.yml`.
5. **`requirements.txt` or fresh project:**
   ```powershell
   # Windows PowerShell (prefer uv if installed globally or via python -m uv):
   python -m uv venv .venv; python -m uv pip install <package>
   # Stdlib venv fallback:
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install <package>
   ```
   *(POSIX equivalent: `python3 -m venv .venv && .venv/bin/python -m pip install <package>`.)*

## Prohibited
- **NEVER** run unisolated global `pip install` inside a project repository.
- **NEVER** switch a project's committed lockfile manager (`Poetry` -> `uv`) without explicit approval.
- **NEVER** rely on `python3` in Windows PowerShell scripts or instructions.

## Output Contract
Deliver strictly in order:
1. **Detected Lockfile & Interpreter** (`uv.lock`/`pyproject.toml`/`requirements.txt` and active `sys.executable`).
2. **Isolated Install / Execution Command** (`python -m uv` or `.\.venv\Scripts\python.exe` command used).
3. **Verification Output** (direct import/version check inside the project environment).
