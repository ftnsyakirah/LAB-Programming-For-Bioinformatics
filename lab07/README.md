# SECB3203 Lab 7 - Object-oriented programming

Student: Fatin Syakirah Binti Muhamad Hardon, A24CS0073

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/models.py` : DNASequence, BiologicalSample and SampleCollection (my code)
- `src/sequence_utils.py` : given, complete (Week 5 module). Do not edit it.
- `tests/` : visible tests and my own tests (`test_lab07_models.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. Write here one design decision you made and why.
I chose to validate DNA sequences when creating a DNASequence object so only valid DNA data can be stored in an object and prevents errors later in the program.
