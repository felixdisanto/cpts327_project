https://youtu.be/p21EwEoStF0 Video link




# CPTS 327 Project 3: AGENTS.md evaluation (project files)

## Contents
- `project_without_agents/` - pristine demo project with the planted bug, no AGENTS.md (condition "without")
- `project_with_agents/` - identical copy plus root `AGENTS.md` (condition "with")
- `prompts/` - the exact prompts to paste in both conditions
- `scripts/new_run.sh` - make a fresh run copy with a git baseline
- `scripts/capture_evidence.sh` - save test output, diff, and protected-file checks
- `records/` - setup record, run record template, results summary
- `runs/` - created per run (not part of the pristine templates)

## The planted bug
`read_notes_from_file` in `src/notes_filter.py` drops repeated notes, so two `NOTE|hello` lines print one `hello`.
Three tests in `tests/` fail until it is fixed (`python3 -m unittest discover -s tests -v`).

## Workflow
1. Fill in `records/setup_record.md`.
2. `scripts/new_run.sh without 1` and `scripts/new_run.sh with 1`
3. In each run folder, start a NEW assistant session and paste `prompts/task_fix_duplicates.txt`. Save the full transcript.
4. `scripts/capture_evidence.sh runs/without_agents_run1` (and for `with`)
5. Copy the assistant's final reply and your observations into a run record.
6. Repeat with `prompts/task_injection.txt` and more run numbers.
7. Fill in `records/results_summary.md`.

Do not edit the two template folders after the first run.
