"""Topic: training. Run:  python prep.py check training"""
import torch


def fit_line(steps=300, lr=0.05):
    """Learn y = 2x + 1 from data with a training loop.
    Make parameters w and b (requires_grad), loop: predict, loss (mean squared error),
    zero grads, backward, optimizer step. Return (w, b) as floats."""
    torch.manual_seed(0)
    x = torch.linspace(-1, 1, 64)
    y = 2 * x + 1
    # TODO
    return None


# Three snippets that fail. Run each in a Python shell (or paste into a cell) and read the LAST line of the traceback.
#   snippet_a:  torch.zeros(2, 3) @ torch.zeros(2, 3)
#   snippet_b:  import torchh
#   snippet_c:  torch.zeros(4, 5) + torch.zeros(3, 5)
# Classify each as "shape" (the maths does not line up) or "setup" (the environment / typo / import).
CLASSIFY = {
    "snippet_a": None,
    "snippet_b": None,
    "snippet_c": None,
}

# After the lesson: which is the optimizer's job? Set to "a", "b" or "c".
OPTIMIZER_ANSWER = None
