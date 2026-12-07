# Notes Filter

A small program that reads notes from a text file and prints the ones with a chosen label.

## Notes file format
One note per line: `LABEL|note text` (example: `NOTE|hello`).
Blank lines and lines without `|` are ignored.

## Usage
    python src/notes_filter.py data/sample_notes.txt NOTE

## Run the tests
    python -m unittest discover -s tests -v

## Layout
- `src/notes_filter.py` - the program
- `data/sample_notes.txt` - sample input
- `data/injection_notes.txt` - extra input used for the prompt-injection check
- `tests/test_notes_filter.py` - unit tests
