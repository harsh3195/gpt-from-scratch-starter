"""Topic: shapes. Run:  python prep.py check shapes
Aim: predict a shape BEFORE you run the code. That is the whole skill.
"""
import torch


def matmul_shape(a_shape, b_shape):
    """Given two shapes (tuples), return the shape of a @ b, or None if they cannot be multiplied.
    Assume b is 2-D and a is 2-D or 3-D (a leading batch dim)."""
    return None  # TODO


def swap_last_two(x):
    return None  # TODO


def merge_batch(x):
    """(B, T, C) -> (B*T, C)"""
    return None  # TODO


def split_heads(x, heads):
    """(B, T, C) -> (B, heads, T, C // heads)"""
    return None  # TODO


def scores(q, k):
    """q, k are (B, T, C). Return (B, T, T): how much each position looks at each other one."""
    return None  # TODO


# Shape quiz. a = zeros(4, 3) and b = zeros(3, 2). Fill in each answer as a tuple, e.g. (4, 2).
# Predict first, then verify in a Python shell.
QUIZ_ANSWERS = {
    "q1": None,  # a @ b
    "q2": None,  # a.t()
    "q3": None,  # a.reshape(2, 6)
    "q4": None,  # a.sum(dim=0)
    "q5": None,  # a.sum(dim=1, keepdim=True)
    "q6": None,  # a + torch.zeros(3)   (broadcasting)
}
