# 04 Running and debugging a training script

**The loop, five steps:**
1. predict: `pred = model(x)`
2. loss: how wrong was it
3. `opt.zero_grad()` clear old gradients
4. `loss.backward()` compute new gradients
5. `opt.step()` update the parameters

**What the optimizer does** (answer in the exercise file):
- a) Computes the loss from predictions and targets.
- b) Updates the parameters using their gradients.
- c) Loads the next batch of data.

**Reading a traceback.** Start at the last line, that is the error. Lines above it are the path to it. Two families:
- *Shape error:* `RuntimeError: mat1 and mat2 shapes cannot be multiplied`, `size of tensor a (4) must match tensor b (3)`. The maths does not line up. Print shapes.
- *Setup error:* `ModuleNotFoundError`, `CUDA out of memory`, `No such file`, `NameError`. The environment, imports or a typo. Not the model.

**Cells:** in Colab or Jupyter, running a cell runs only that cell. If a variable "does not exist", you probably did not run the earlier cell. Restart and run all is the reset button.

No gradient derivations here. Just: the optimizer nudges each parameter a little against its gradient.

Exercise file: `exercises/p04_training.py`.
