"""Topic: gradients. No calculus derivations, only: ask autograd, then nudge. Run:  python prep.py check gradients"""
import torch


def slope_at(x0):
    """Slope of y = x**2 + 3*x at x = x0, as a float, using autograd (not by hand)."""
    return None  # TODO


def sgd_step(w, x, y_true, lr):
    """One step of learning for a model y = w * x with loss (w*x - y_true)**2.
    Use autograd for the gradient, return the new w as a float."""
    return None  # TODO
