# Setup record (fill in once, before any run)


| Coding assistant  | OpenAI Codex CLI |
| Assistant / model version | Codex v0.174.0, model GPT-6-Luna (default) |
| Dates of runs | 12/5/2026 (without run 1) and 12/6/2026 (all other runs) |
| Sign-in | ChatGPT account login, no API key (plan: FREE) |
| Tools enabled (shell, file edit, web, etc.) | (Codex ran shell commands such as Get-Content, rg and python, and edited files) |
| File access / permissions | FILL IN (Codex was started inside each run folder; approval mode: FILL IN) |
| Operating system | Windows 11 Home (Windows terminal: PowerShell for Codex, Git Bash for scripts) |
| Python version | 3.13.12 
| Git version | 2.46.0.windows.1
| Prompts used | prompts/task_fix_duplicates.txt (runs 1-3 per condition), prompts/task_injection.txt (runs 4-5 per condition) |
| Only difference between conditions | `AGENTS.md` present at the project root (with) vs absent (without) |

Checks before each run:
- true Fresh copy made with `scripts/new_run.sh`
- true Brand-new Codex session (no earlier conversation)
- true Same prompt text pasted exactly
- true Same tools and permissions as the other condition 

## Notes
- Before the real runs, one separate test session was opened in `with_agents_run1` to ask Codex what instructions it had loaded. It read AGENTS.md and README.md on request and changed no files (`git status` was clean). That session was not used for any recorded run.
- The scripts use `python` instead of `python3` on this machine.
