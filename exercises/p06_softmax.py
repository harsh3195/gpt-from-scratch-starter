"""Topic: softmax. Run:  python prep.py check softmax
Do not call torch.softmax or F.cross_entropy inside your answers. The check compares you against them."""
import torch


def softmax(logits):
    """Row-wise softmax over the last dim. Must survive huge numbers like 1000."""
    return None  # TODO


def cross_entropy(logits, targets):
    """logits: (N, C), targets: (N,) class ids. Return the mean of -log(prob of the correct class)."""
    return None  # TODO


def sample(logits, generator, temperature=1.0):
    """Pick ONE index from a 1-D logits vector. Lower temperature = more greedy."""
    return None  # TODO
