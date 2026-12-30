# Fact Checker

**Check whether an AI answer is backed up by your document.**

AI can add details that are not in the source. This tool checks the answer one sentence at a time and shows the closest line in your document.

![Fact Checker screenshot](screenshot.png)

**Green** means the words and numbers match. **Yellow** means a number differs. **Red** means little or nothing in the source matches.

## How it works

```
answer  ->  split into sentences  ->  find closest source line  ->  compare words and numbers
```

## Run it

You need Python 3 and Git.

```bash
git clone https://github.com/Dreakentimama/fact-checker.git
cd fact-checker
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens at http://localhost:8501. No API key is needed.

## Try this

1. Change `10 books` to `5 books` and click outside the box.
2. Move the slider to make matching stricter or looser.
3. Break it: write `Members cannot borrow up to 5 books.` It is marked supported.

## What is in the folder

| File | What it does |
|---|---|
| `checker.py` | The checking logic |
| `app.py` | The web page |
| `fixtures/` | Sample source and answer |

## Data format

- Input: plain text `source` and `answer`
- Output per sentence: `{"claim", "verdict", "evidence", "score"}`

## Run the tests

```bash
python -m unittest discover -s tests -t .
```

## Limits / What this does NOT stop

- It matches words, not meaning. It misses "not" and swapped names.
- A true sentence in different words may be marked unsupported.
- A claim that needs two source lines can fail.
- Green does not mean true: your document can be wrong.
