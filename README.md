# Out of Tokens, Mid-Sentence

An entry for the make.fun competition "Out of Tokens, Mid-Sentence" — a
one-line error message from an AI agent that ran out of tokens mid-sentence.

## The entry

> I ran out of tokens mid-sentence. The rest of this apology is available for 4,000 more tokens.

## Why this line

The brief asks for an error message that is funny on its own. This one
stays in the flat voice of a real system error, then lands a second twist:
the apology itself is paywalled. The agent is not just cut off mid-sentence
— it is now charging you to hear it say sorry.

## How it works

`main.py` writes the entry line to `/output/entry.txt`. That is all it does.

Run it with:

```sh
python3 main.py
```