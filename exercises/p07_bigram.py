"""Topic: bigram. Predict the next letter from only the current letter. Run:  python prep.py check bigram
data/names.txt: ~28,000 Indian first names, one per line, lowercase (cleaned from indic-name-forge, MIT). Karpathy's list is data/names_makemore.txt (set NAMES_FILE=data/names_makemore.txt to use it)."""
import torch


def build_counts(words):
    """Return (N, stoi). '.' is index 0 (start and end marker), 'a'..'z' are 1..26.
    N[i, j] = how often letter j follows letter i. Every word is treated as '.' + word + '.'."""
    return None  # TODO


def to_probs(N):
    """Counts -> probabilities. Add 1 to every count first (smoothing). Each row sums to 1."""
    return None  # TODO


def avg_nll(words, P, stoi):
    """Average negative log likelihood per pair over all words. Lower is better. Random guessing is ln(27) = 3.30."""
    return None  # TODO


def sample_name(P, stoi, generator):
    """Start at '.', sample next letters from P until '.' appears again. Return the name without dots."""
    return None  # TODO
