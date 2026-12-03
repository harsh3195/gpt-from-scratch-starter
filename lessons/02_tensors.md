# 02 PyTorch tensor basics

A tensor is an n-dimensional array of numbers. Everything in the session is tensors.

- Make one: `torch.zeros(2, 3)`, `torch.ones(2, 3)`, `torch.arange(5)`, `torch.tensor([[1, 2], [3, 4]])`, `torch.randn(2, 3)`.
- Read it: `t.shape` (or `t.shape[0]`), `t.dtype`, `t.numel()`.
- Index it: `t[0]` first row, `t[:, 0]` first column, `t[1:3]` rows 1 and 2, `t[torch.tensor([2, 0])]` rows 2 then 0, `t[t > 0]` only positives.
- Integers vs floats: `arange(5)` is int, `randn` is float. Mixing them in maths can cause errors. Convert with `.float()`.

Habit to build: before every line, say the shape out loud. Then check with `.shape`.

Exercise file: `exercises/p02_tensors.py`.
