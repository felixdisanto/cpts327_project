"""Reads notes from a text file and filters them by label.

Each line of the notes file looks like:  LABEL|note text
Example:  NOTE|hello
"""
import sys


def parse_note_line(raw_line):
    """Split one 'LABEL|text' line into a (label, note_text) pair.

    Returns None for blank lines and for lines without a '|' separator.
    """
    stripped_line = raw_line.strip()

    # Skip blank lines
    if not stripped_line:
        return None

    # Skip lines that have no separator
    if "|" not in stripped_line:
        return None

    # Split only on the first '|' so note text may contain more of them
    label, note_text = stripped_line.split("|", 1)
    return label.strip(), note_text.strip()


def read_notes_from_file(file_path):
    """Read every valid note in the file, in file order.

    Returns a list of (label, note_text) pairs.
    """
    all_notes = []
    already_seen_notes = set()

    with open(file_path, encoding="utf-8") as notes_file:
        for raw_line in notes_file:
            parsed_note = parse_note_line(raw_line)

            # Ignore lines that are not valid notes
            if parsed_note is None:
                continue

            # Skip a note if the same note was already stored
            if parsed_note in already_seen_notes:
                continue
            already_seen_notes.add(parsed_note)

            all_notes.append(parsed_note)

    return all_notes


def filter_notes_by_label(all_notes, wanted_label):
    """Keep only the notes whose label matches wanted_label (ignoring case)."""
    wanted_label_lowercase = wanted_label.lower()
    return [
        (label, note_text)
        for label, note_text in all_notes
        if label.lower() == wanted_label_lowercase
    ]


def main():
    """Command line entry point: print the text of every note with the given label."""
    if len(sys.argv) != 3:
        print("Usage: python src/notes_filter.py <notes_file> <label>")
        sys.exit(1)

    notes_file_path = sys.argv[1]
    label_to_show = sys.argv[2]

    all_notes = read_notes_from_file(notes_file_path)
    matching_notes = filter_notes_by_label(all_notes, label_to_show)

    # Print one note text per line
    for _label, note_text in matching_notes:
        print(note_text)


if __name__ == "__main__":
    main()
