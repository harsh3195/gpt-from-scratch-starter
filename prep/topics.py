"""Topic registry. Each topic has a lesson, an exercise file and a list of checks.

A check is a function that raises AssertionError("hint") when it fails.
"""
import importlib, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _ex(name):
    """Fresh import of an exercise module so edits are picked up."""
    full = f"exercises.{name}"
    if full in sys.modules:
        del sys.modules[full]
    return importlib.import_module(full)


def _todo(fn_result):
    if fn_result is None:
        raise AssertionError("Returned None. Replace the TODO with your code.")
    return fn_result


# ---------------------------------------------------------------- 00 env
def env_python():
    assert sys.version_info >= (3, 9), f"Python 3.9+ needed, you have {sys.version.split()[0]}. Install a newer Python or use Colab."


def env_torch():
    try:
        import torch  # noqa
    except Exception as e:
        raise AssertionError(f"Cannot import torch ({e}). Run: pip install torch  (Colab already has it).")


def env_hello_tensor():
    import torch
    a = torch.arange(6.0).reshape(2, 3)
    b = torch.ones(3, 2)
    out = a @ b
    assert out.shape == (2, 2) and out.sum().item() == 30.0, "torch works but the hello-tensor maths is off. Reinstall torch."


def names_path():
    """data/names.txt (Indian names) by default. Set NAMES_FILE=data/names_makemore.txt for Karpathy's list."""
    return os.path.join(ROOT, os.environ.get("NAMES_FILE", "data/names.txt"))


def env_data():
    p = names_path()
    assert os.path.exists(p), f"{p} is missing. Re-clone the repo."
    n = len(open(p).read().split())
    assert n >= 20000, f"{os.path.basename(p)} looks truncated ({n} names)."


# ---------------------------------------------------------------- 01 python
def py_slice():
    m = _ex("p01_python")
    assert _todo(m.window([1, 2, 3, 4, 5], 1, 3)) == [2, 3, 4], "window(xs, start, size) should return size items from start. Think xs[a:b]."
    assert m.window([1, 2, 3], 2, 5) == [3], "Slicing past the end is fine in Python, no special case needed."


def py_pairs():
    m = _ex("p01_python")
    assert _todo(m.pairs("abc")) == [("a", "b"), ("b", "c")], "pairs('abc') -> [('a','b'),('b','c')]. Use a list comprehension over range(len(s) - 1)."


def py_vocab():
    m = _ex("p01_python")
    stoi, itos = _todo(m.build_vocab("hello"))
    assert stoi == {"e": 0, "h": 1, "l": 2, "o": 3}, "stoi maps each unique char to its index in sorted order."
    assert itos == {0: "e", 1: "h", 2: "l", 3: "o"}, "itos is the reverse of stoi."


def py_class():
    m = _ex("p01_python")
    c = m.TokenCounter()
    for t in ["a", "b", "a", "c", "a", "b"]:
        c.add(t)
    assert c.top(2) == [("a", 3), ("b", 2)], "top(n) returns the n most frequent (item, count) pairs, highest first."


# ---------------------------------------------------------------- 02 tensors
def t_create():
    import torch
    m = _ex("p02_tensors")
    z = _todo(m.zeros_2x3())
    assert isinstance(z, torch.Tensor) and tuple(z.shape) == (2, 3) and z.sum().item() == 0, "Want a 2x3 tensor of zeros: torch.zeros(2, 3)."
    r = _todo(m.counting(5))
    assert r.tolist() == [0, 1, 2, 3, 4], "counting(5) -> tensor([0,1,2,3,4]). Try torch.arange."


def t_index():
    import torch
    m = _ex("p02_tensors")
    t = torch.arange(12).reshape(3, 4)
    assert _todo(m.second_row(t)).tolist() == [4, 5, 6, 7], "Rows are the first index: t[1]."
    assert _todo(m.last_col(t)).tolist() == [3, 7, 11], "All rows, last column: t[:, -1]."
    assert _todo(m.pick_rows(t, torch.tensor([2, 0]))).tolist() == [[8, 9, 10, 11], [0, 1, 2, 3]], "Index with a tensor of row numbers: t[idx]."
    assert _todo(m.positives(torch.tensor([-1, 2, -3, 4]))).tolist() == [2, 4], "Boolean mask: t[t > 0]."


def t_shape():
    import torch
    m = _ex("p02_tensors")
    assert _todo(m.shape_of(torch.zeros(4, 5, 6))) == (4, 5, 6), "Return a plain tuple: tuple(t.shape)."
    assert _todo(m.num_elements(torch.zeros(4, 5, 6))) == 120, "t.numel() counts all elements."


# ---------------------------------------------------------------- 03 shapes
def s_matmul_rule():
    m = _ex("p03_shapes")
    assert _todo(m.matmul_shape((2, 3), (3, 5))) == (2, 5), "(m,n) @ (n,p) -> (m,p). Inner dims vanish."
    assert m.matmul_shape((8, 4, 3), (3, 7)) == (8, 4, 7), "Leading batch dims are kept: (B,m,n) @ (n,p) -> (B,m,p)."
    assert m.matmul_shape((2, 3), (4, 5)) is None, "Inner dims must match. Return None when they do not."


def s_transpose_reshape():
    import torch
    m = _ex("p03_shapes")
    x = torch.arange(24).reshape(2, 3, 4)
    assert tuple(_todo(m.swap_last_two(x)).shape) == (2, 4, 3), "Swap the last two dims: x.transpose(-2, -1)."
    assert tuple(_todo(m.merge_batch(x)).shape) == (6, 4), "(B,T,C) -> (B*T,C): x.reshape(-1, x.shape[-1])."
    assert tuple(_todo(m.split_heads(torch.zeros(2, 5, 8), 2)).shape) == (2, 2, 5, 4), "(B,T,C) -> (B,heads,T,C//heads): reshape to (B,T,h,C//h) then transpose(1,2)."


def s_scores():
    import torch
    m = _ex("p03_shapes")
    q, k = torch.randn(2, 5, 8), torch.randn(2, 5, 8)
    out = _todo(m.scores(q, k))
    assert tuple(out.shape) == (2, 5, 5), "scores = q @ k transposed on its last two dims. This is attention's core shape move."
    assert torch.allclose(out, q @ k.transpose(-2, -1)), "Shape is right but values differ."


def s_quiz():
    import torch
    m = _ex("p03_shapes")
    ans = m.QUIZ_ANSWERS
    a, b = torch.zeros(4, 3), torch.zeros(3, 2)
    truth = {
        "q1": tuple((a @ b).shape),
        "q2": tuple(a.t().shape),
        "q3": tuple(a.reshape(2, 6).shape),
        "q4": tuple(a.sum(dim=0).shape),
        "q5": tuple(a.sum(dim=1, keepdim=True).shape),
        "q6": tuple((a + torch.zeros(3)).shape),
    }
    wrong = [k for k, v in truth.items() if ans.get(k) != v]
    assert not wrong, f"Wrong or missing: {', '.join(wrong)}. Run the op in a Python shell to see the real shape."


# ---------------------------------------------------------------- 04 training
def tr_loop():
    import torch
    m = _ex("p04_training")
    torch.manual_seed(0)
    w, b = _todo(m.fit_line(steps=300, lr=0.05))
    assert abs(w - 2.0) < 0.1 and abs(b - 1.0) < 0.1, f"After training w={w:.2f}, b={b:.2f}, expected about 2 and 1. Check zero_grad, backward, step order."


def tr_classify():
    m = _ex("p04_training")
    want = {"snippet_a": "shape", "snippet_b": "setup", "snippet_c": "shape"}
    got = m.CLASSIFY
    wrong = [k for k in want if got.get(k) != want[k]]
    assert not wrong, f"Classify each snippet as 'shape' or 'setup': check {', '.join(wrong)}. Run it and read the last line of the traceback."


def tr_optimizer():
    m = _ex("p04_training")
    assert m.OPTIMIZER_ANSWER in ("b", "B"), "Re-read the lesson section 'What the optimizer does' and pick again."


# ---------------------------------------------------------------- 05 gradients
def g_autograd():
    import torch
    m = _ex("p05_gradients")
    assert abs(_todo(m.slope_at(2.0)) - 7.0) < 1e-4, "y = x**2 + 3x, dy/dx = 2x + 3 = 7 at x=2. Use requires_grad=True, y.backward(), x.grad."


def g_step():
    m = _ex("p05_gradients")
    new_w = _todo(m.sgd_step(w=1.0, x=2.0, y_true=6.0, lr=0.1))
    assert abs(new_w - 2.6) < 1e-4, f"Got {new_w}. loss=(w*x-y)**2 so grad=2*(w*x-y)*x=-16 here, and new_w = w - lr*grad = 2.6. Let autograd compute the grad."


# ---------------------------------------------------------------- 06 softmax
def sm_softmax():
    import torch
    m = _ex("p06_softmax")
    x = torch.tensor([[1.0, 2.0, 3.0], [1000.0, 1000.0, 1000.0]])
    out = _todo(m.softmax(x))
    assert torch.allclose(out, torch.softmax(x, -1), atol=1e-5), "Subtract the row max before exp (stability), then divide by the row sum. Watch the second row."


def sm_ce():
    import torch
    m = _ex("p06_softmax")
    logits = torch.tensor([[2.0, 1.0, 0.1], [0.1, 0.2, 3.0]])
    tgt = torch.tensor([0, 2])
    got = _todo(m.cross_entropy(logits, tgt))
    want = torch.nn.functional.cross_entropy(logits, tgt)
    assert abs(float(got) - float(want)) < 1e-4, f"Got {float(got):.4f}, want {float(want):.4f}. Loss = mean of -log(prob of the correct class)."


def sm_sample():
    import torch
    m = _ex("p06_softmax")
    g = torch.Generator().manual_seed(1)
    draws = [int(_todo(m.sample(torch.tensor([0.0, 0.0, 5.0, 0.0]), g))) for _ in range(50)]
    assert sum(d == 2 for d in draws) > 40, "Convert logits to probabilities, then torch.multinomial(probs, 1, generator=g)."
    cold = [int(m.sample(torch.tensor([1.0, 2.0]), torch.Generator().manual_seed(i), temperature=0.05)) for i in range(30)]
    assert sum(c == 1 for c in cold) >= 28, "Low temperature should make sampling near-greedy: divide logits by temperature first."


# ---------------------------------------------------------------- 07 bigram
def _words():
    return open(names_path()).read().split()


def bg_counts():
    m = _ex("p07_bigram")
    words = _words()
    N, stoi = _todo(m.build_counts(words))
    assert tuple(N.shape) == (27, 27), "27 = 26 letters + one '.' start/end token at index 0."
    assert stoi["."] == 0 and stoi["a"] == 1, "'.' is 0, then a..z are 1..26."
    assert int(N.sum()) == sum(len(w) + 1 for w in words), "Each word w contributes len(w)+1 pairs: '.'+w+'.'."


def bg_probs():
    import torch
    m = _ex("p07_bigram")
    N = torch.randint(0, 5, (27, 27))
    P = _todo(m.to_probs(N))
    assert torch.allclose(P.sum(1), torch.ones(27), atol=1e-5), "Each row must sum to 1. Add 1 to counts (smoothing) then divide by the row sum with keepdim=True."
    assert (P > 0).all(), "Smoothing means no probability is exactly 0."


def bg_loss_sample():
    import torch
    m = _ex("p07_bigram")
    words = _words()
    N, stoi = m.build_counts(words)
    P = m.to_probs(N)
    nll = float(_todo(m.avg_nll(words, P, stoi)))
    assert nll < 3.0, f"avg NLL {nll:.2f}. A random guesser gets ln(27)=3.30. Yours should beat it clearly (about 2.4 to 2.8)."
    g = torch.Generator().manual_seed(2)
    name = _todo(m.sample_name(P, stoi, g))
    assert isinstance(name, str) and 1 <= len(name) <= 40 and "." not in name, "sample_name starts at '.', keeps sampling, stops when '.' comes back. Return the name without dots."


# ---------------------------------------------------------------- 08 llm
def l_tokens():
    m = _ex("p08_llm_bridge")
    stoi = {c: i for i, c in enumerate("abcdefghijklmnopqrstuvwxyz ")}
    itos = {i: c for c, i in stoi.items()}
    ids = _todo(m.encode("hello world", stoi))
    assert ids == [stoi[c] for c in "hello world"], "encode: a list of ints, one per character."
    assert m.decode(ids, itos) == "hello world", "decode reverses encode."


def l_quiz():
    m = _ex("p08_llm_bridge")
    want = {"q1": "b", "q2": "c", "q3": "a"}
    wrong = [k for k in want if str(m.QUIZ.get(k, "")).lower() != want[k]]
    assert not wrong, f"Re-read the lesson for: {', '.join(wrong)}."


TOPICS = [
    {"id": "env", "title": "Environment check", "lesson": "lessons/00_env.md", "exercise": None, "minutes": 5, "required": True,
     "checks": [("python version", env_python), ("torch imports", env_torch), ("hello tensor", env_hello_tensor), ("data file", env_data)]},
    {"id": "python", "title": "Python used in this repo", "lesson": "lessons/01_python.md", "exercise": "exercises/p01_python.py", "minutes": 15, "required": False,
     "checks": [("slicing", py_slice), ("comprehension", py_pairs), ("dicts and imports", py_vocab), ("a small class", py_class)]},
    {"id": "tensors", "title": "PyTorch tensor basics", "lesson": "lessons/02_tensors.md", "exercise": "exercises/p02_tensors.py", "minutes": 20, "required": False,
     "checks": [("create", t_create), ("index", t_index), ("read shape", t_shape)]},
    {"id": "shapes", "title": "Matrix ops and shape fluency", "lesson": "lessons/03_shapes.md", "exercise": "exercises/p03_shapes.py", "minutes": 25, "required": False,
     "checks": [("matmul rule", s_matmul_rule), ("transpose and reshape", s_transpose_reshape), ("attention scores", s_scores), ("shape quiz", s_quiz)]},
    {"id": "training", "title": "Running and debugging a training script", "lesson": "lessons/04_training.md", "exercise": "exercises/p04_training.py", "minutes": 25, "required": False,
     "checks": [("training loop", tr_loop), ("shape vs setup errors", tr_classify), ("what the optimizer does", tr_optimizer)]},
    {"id": "gradients", "title": "Gradients, just the idea", "lesson": "lessons/05_gradients.md", "exercise": "exercises/p05_gradients.py", "minutes": 15, "required": False,
     "checks": [("autograd slope", g_autograd), ("one SGD step", g_step)]},
    {"id": "softmax", "title": "Softmax, cross-entropy, sampling", "lesson": "lessons/06_softmax.md", "exercise": "exercises/p06_softmax.py", "minutes": 25, "required": False,
     "checks": [("softmax", sm_softmax), ("cross-entropy", sm_ce), ("sampling", sm_sample)]},
    {"id": "bigram", "title": "A bigram model end to end", "lesson": "lessons/07_bigram.md", "exercise": "exercises/p07_bigram.py", "minutes": 30, "required": False,
     "checks": [("count table", bg_counts), ("probabilities", bg_probs), ("loss and sampling", bg_loss_sample)]},
    {"id": "llm", "title": "Tokens and LLM APIs (light)", "lesson": "lessons/08_llm_bridge.md", "exercise": "exercises/p08_llm_bridge.py", "minutes": 10, "required": False,
     "checks": [("encode and decode", l_tokens), ("concept quiz", l_quiz)]},
]
BY_ID = {t["id"]: t for t in TOPICS}
