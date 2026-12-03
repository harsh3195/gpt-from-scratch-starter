# 06 Softmax, cross-entropy, sampling

This is how a model's raw scores become text.

- **Logits:** raw scores, any size, one per option (here, per next character).
- **Softmax:** `exp(x) / sum(exp(x))`. Turns scores into probabilities that sum to 1. Stability trick: subtract the max first, otherwise `exp(1000)` is infinity.
- **Cross-entropy:** the loss. Take the probability the model gave the CORRECT option, take `-log` of it, average. Give the right answer prob 1, loss 0. Give it prob 0.01, loss is large.
- **Sampling:** `torch.multinomial(probs, 1)` picks one option by probability. **Temperature** divides logits first: below 1 sharper (near greedy), above 1 flatter (more random).

Exercise file: `exercises/p06_softmax.py`.
