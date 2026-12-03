# 03 Matrix ops and shape fluency

Not linear algebra. Only: what happens to the shape.

- **Matmul:** `(m, n) @ (n, p) -> (m, p)`. The inner `n` must match and disappears. With a batch in front, the batch is kept: `(B, m, n) @ (n, p) -> (B, m, p)`.
- **Transpose:** `x.transpose(-2, -1)` swaps the last two dims. `x.t()` does it for 2-D.
- **Reshape:** `x.reshape(a, b)` regroups the same numbers. Total count must stay the same. `-1` means "work it out".
- **Broadcasting:** shapes line up from the RIGHT. A dim of 1 (or a missing dim) stretches. `(4, 3) + (3,)` works. `(4, 5) + (3, 5)` does not.
- **sum with dim:** `x.sum(dim=0)` removes dim 0. `keepdim=True` keeps it as size 1.

Why it matters: attention is `q @ k.transpose(-2, -1)`. If you can predict that shape, you can read the model.

Exercise file: `exercises/p03_shapes.py`. The quiz at the bottom: predict first, then run.
