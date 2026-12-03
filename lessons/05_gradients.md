# 05 Gradients, just the idea

A gradient answers: "if I nudge this number up a tiny bit, does the loss go up or down, and how fast?"

`w = torch.tensor(1.0, requires_grad=True)`, compute a loss from `w`, call `loss.backward()`, and `w.grad` holds that answer.

Learning is: `w = w - lr * w.grad`. Move against the slope. `lr` (learning rate) sets step size. Too big overshoots, too small crawls.

Two traps: gradients accumulate across `backward()` calls unless you zero them. And you cannot update a `requires_grad` tensor in place without `torch.no_grad()`.

Exercise file: `exercises/p05_gradients.py`.
