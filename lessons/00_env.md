# 00 Environment

Goal: `python prep.py check env` prints four PASS lines.

Pick one:
- **Colab (easiest):** open a notebook, run `!git clone <repo-url> && cd gpt-from-scratch-starter && python prep.py check env`. Torch is preinstalled.
- **Local:** `python -m venv .venv`, activate it, `pip install -r requirements.txt`. A GPU is not needed for the prep work.

If a check fails, read the hint, fix that one thing, rerun. Do not skim past a failing line.

Reading a traceback: read the LAST line first. `ModuleNotFoundError` or `ImportError` means setup. `RuntimeError: mat1 and mat2 shapes cannot be multiplied` means shape.
