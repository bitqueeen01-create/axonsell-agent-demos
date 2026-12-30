# AxonSell Enquiry Automation Demo

Independent demo. Fictional enquiry. Not client work. No sales result claimed.

## What this demo shows

- A fictional enquiry becomes a summary: language, product, need, budget and timeline.
- Missing information is listed instead of guessed.
- A draft reply is prepared in English, French or Arabic.
- The status stays awaiting human approval. Nothing is sent automatically.

Checked result on 30 December 2026: 5 of 5 tests passed.

## Files

- `agent.py` working demo logic
- `test_agent.py` test cases in English, French and Arabic, including missing information
- `test-transcript.md` example output

## Run

Python 3.8 or newer, standard library only, nothing to install.

```bash
echo "Hello I sell a serum, need a demo video, budget 500 EUR, timeline 2 weeks" | python3 agent.py
python3 test_agent.py
```

## Limits

Demo data is fictional. A real version needs approved business information, a human approval step before sending, and testing before launch. No unsupervised customer communication.
