# Build a GPT from scratch: prep kit

About 2 hours of optional-but-recommended prep so the 3 hour session is spent building, not fixing installs. You can skip any topic you already know.

## 1. Get set up (5 min)

Colab: open a notebook and run
```
!git clone <this-repo-url>
%cd gpt-from-scratch-starter
!python prep.py check env
```
Local: `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && python prep.py check env`

You want four PASS lines.

## 2. Pick your path

**With a coding agent (recommended).** Open this folder in Claude Code, Cursor, Codex, or similar, and say: "Use SKILL.md and help me prep." It coaches Socratically: it asks questions, you write the code, and every reply ends with your progress report. Tell it which topics you already know and it will skip them.

**On your own.** Read `lessons/`, edit the matching file in `exercises/`, run `python prep.py check <topic>`.

## Topics

| id | topic | ~min |
|---|---|---|
| env | environment check (cannot skip) | 5 |
| python | Python used in this repo | 15 |
| tensors | PyTorch tensor basics | 20 |
| shapes | matmul, transpose, reshape, shape fluency | 25 |
| training | run and debug a training script | 25 |
| gradients | gradients, just the idea | 15 |
| softmax | softmax, cross-entropy, sampling | 25 |
| bigram | a bigram model end to end | 30 |
| llm | tokens and LLM APIs (light) | 10 |

## Commands

```
python prep.py                  progress report
python prep.py check <id|all>
python prep.py skip <id>        python prep.py unskip <id>
python prep.py next
```

Progress is saved in `progress.json` (local only, git-ignored). When the report says READY, you are set. Bring a machine or Colab that passes `python prep.py check env`.

## Note from AccioJob

This kit comes from AccioJob, which also runs a 12-week Agentic Systems Fellowship for working engineers: https://acciojob.com/agentic-systems-fellowship . Optional. Nothing here depends on it.

## Data

`data/names.txt`: ~28k Indian first names, cleaned by `scripts/clean_names.py` from the MIT-licensed [indic-name-forge](https://github.com/Shaurya-Sethi/indic-name-forge) list (raw copy in `data/raw/`). `data/names_makemore.txt`: Karpathy's makemore names (MIT), for following his video exactly: set `NAMES_FILE=data/names_makemore.txt`. Licenses: `data/LICENSE-*.txt`.
