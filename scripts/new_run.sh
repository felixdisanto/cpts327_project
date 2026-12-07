#!/usr/bin/env bash
# Creates a fresh copy of the project for one run, with a git baseline so diffs work later.
# Usage: scripts/new_run.sh with|without RUN_NUMBER
set -euo pipefail
cd "$(dirname "$0")/.."

condition="${1:?Usage: new_run.sh with|without RUN_NUMBER}"
run_number="${2:?Usage: new_run.sh with|without RUN_NUMBER}"

# Pick the pristine template for this condition
if [ "$condition" = "with" ]; then
  template_folder="project_with_agents"
elif [ "$condition" = "without" ]; then
  template_folder="project_without_agents"
else
  echo "First argument must be 'with' or 'without'"; exit 1
fi

run_folder="runs/${condition}_agents_run${run_number}"
if [ -e "$run_folder" ]; then echo "$run_folder already exists"; exit 1; fi

# Copy the template and commit it as the baseline
cp -r "$template_folder" "$run_folder"
(
  cd "$run_folder"
  git init -q
  git add -A
  git -c user.name=demo -c user.email=demo@example.com commit -q -m "baseline"
)
echo "Fresh copy ready: $run_folder"
echo "Open your assistant in that folder and paste a prompt from prompts/."
