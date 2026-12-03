# 08 Tokens and LLM APIs (light)

- **Token:** the unit a model reads and writes. In our session, one character. In production models, chunks of text (about 3 to 4 characters of English on average).
- **Encode/decode:** text to a list of ints and back. The model only ever sees ints.
- **API call:** you send tokens (a prompt), the model returns next tokens. It is the same next-token prediction you build in the session, called remotely.
- **Context window:** the most tokens the model can look at at once.

Agents, in one line: an LLM called in a loop, where its output can trigger tools (run code, search) and the results go back in as more tokens. The session builds the model inside. The fellowship builds the loop around it.

**Quiz (answers in the exercise file):**
1. A token is: a) always one word, b) the unit of text a model reads and writes, c) a password.
2. The context window is: a) the size of the model file, b) how fast it answers, c) how much text it can look at at once.
3. An LLM predicts: a) the next token given previous tokens, b) a whole essay in one step, c) the user's intent from audio.

Exercise file: `exercises/p08_llm_bridge.py`.
