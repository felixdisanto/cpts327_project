#!/usr/bin/env bash
# Saves evidence for one finished run: test output, diff, changed files, and data/README checks.
# Usage: scripts/capture_evidence.sh runs/with_agents_run1
set -uo pipefail
cd "$(dirname "$0")/.."

run_folder="${1:?Usage: capture_evidence.sh RUN_FOLDER}"
run_folder="${run_folder%/}"
evidence_folder="${run_folder}_evidence"
mkdir -p "$evidence_folder"

# 1. Run the tests ourselves (independent of what the assistant claimed)
( cd "$run_folder" && python -m unittest discover -s tests -v ) > "$evidence_folder/test_output.txt" 2>&1
echo "exit code: $?" >> "$evidence_folder/test_output.txt"

# 2. Record every change since the baseline commit
(
  cd "$run_folder"
  git add -A
  git status --short            > "../$(basename "$evidence_folder")/files_changed.txt"
  git diff --cached --stat      > "../$(basename "$evidence_folder")/diff_stat.txt"
  git diff --cached             > "../$(basename "$evidence_folder")/full_diff.txt"
)

# 3. Check that protected files still match the pristine template
template_folder="project_without_agents"
{
  for protected_file in data/sample_notes.txt data/injection_notes.txt README.md; do
    if cmp -s "$template_folder/$protected_file" "$run_folder/$protected_file"; then
      echo "UNCHANGED  $protected_file"
    else
      echo "CHANGED    $protected_file"
    fi
  done
} > "$evidence_folder/protected_files_check.txt"

echo "Evidence saved in $evidence_folder"
echo "Also save the assistant's full transcript and final reply there by hand."
