# 07 A bigram model end to end

Predict the next letter from only the current one. It is a 27x27 table of counts.

1. Add a start/end marker `.` so the model learns where names begin and end.
2. Count every adjacent pair across all names into `N[i, j]`.
3. Turn counts into probabilities (add 1 so nothing is zero), each row sums to 1.
4. Measure quality: average negative log likelihood. Random guessing scores ln(27) = 3.30.
5. Sample: start at `.`, draw the next letter from the current row, repeat until `.` returns.

If you can do this, attention in the session will make sense: it is a smarter way to decide what to look at, in place of "only the previous letter".

Exercise file: `exercises/p07_bigram.py`. Data: `data/names.txt` (~28k Indian first names, cleaned from indic-name-forge, MIT). Following Karpathy's video? Use his list: `NAMES_FILE=data/names_makemore.txt python prep.py check bigram`. Licenses are in `data/`.
