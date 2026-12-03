# 01 Python used in this repo

Only what the starter code uses. If you write Python at work, skip this (`python prep.py skip python`).

- **Functions and return:** `def f(x): return x + 1`. A function with no return gives `None`.
- **Slicing:** `xs[a:b]` is items a up to b-1. `xs[:3]` first three, `xs[-1]` last, `xs[::2]` every second. Going past the end is fine.
- **Comprehensions:** `[f(x) for x in xs if cond]` builds a list. Dict version: `{k: v for k, v in pairs}`.
- **Imports:** `import torch`, `from collections import defaultdict`. `torch.zeros` means "the `zeros` inside `torch`".
- **Classes:** `class A:` with `__init__(self)` to set up and methods that use `self.something`. Models in PyTorch are classes, so this one matters later.
- **Useful built-ins:** `sorted`, `set`, `zip`, `enumerate`, `len`, `max`.

Exercise file: `exercises/p01_python.py`.
