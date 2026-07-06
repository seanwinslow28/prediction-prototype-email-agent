---
description: Commit modified/uncommitted files, push to a safe branch, and open a PR
argument-hint: "[commit message]"
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git branch:*), Bash(git checkout:*), Bash(git log:*), Bash(git add:*), Bash(git commit:*), Bash(git push:*), Bash(gh pr view:*), Bash(gh pr create:*)
---

Run the "ship it" loop: turn whatever is modified or uncommitted in the working tree into a
pushed branch with an open PR. Leave `main` untouched and do NOT merge.

1. **Survey.** Run `git status --short` and `git diff` (staged + unstaged) to see what actually
   changed. If there is nothing to commit, say so and stop — do not create an empty commit or an
   empty PR.
2. **Check for secrets.** Scan the changed/untracked file list for anything that smells like
   credentials (`.env`, `*.pem`, `credentials.json`, API keys, etc). If you see one, warn me and
   ask before staging it — never commit it silently.
3. **Safe branch.**
   - If we're on `main`, create a new branch off it before touching anything:
     `git checkout -b <short-kebab-name>`, where the name summarizes the change (e.g.
     `add-ship-command`). Never commit directly to `main`.
   - If we're already on a feature branch, stay on it and keep going.
4. **Stage specific files.** `git add <path> <path> ...`, naming each changed/untracked file
   explicitly. Never use `git add -A` or `git add .`.
5. **Commit.** Draft a Conventional Commits message (`feat|fix|chore|docs(scope): summary`) that
   captures *why* the change was made, based on the diff — not a play-by-play of what changed. If
   `$ARGUMENTS` was passed, use it as the summary instead of inferring one. Use a HEREDOC so
   multi-line bodies format correctly, e.g.:
   ```
   git commit -m "$(cat <<'EOF'
   feat(scope): short summary

   Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
   EOF
   )"
   ```
6. **Push.** `git push -u origin <branch>` — plain push, no `--force`, no `--no-verify`.
7. **Open or update the PR.**
   - Run `gh pr view <branch>` first. If a PR already exists for this branch, the push above
     already updated it — just report its URL, don't create a second one.
   - Otherwise `gh pr create --fill` (or with a short title/body drafted from the commit message).
8. **Report.** Print the PR URL and remind me that merging is my call — never merge automatically.

Never skip hooks (`--no-verify`), never force-push, and never commit or push directly to `main`.
If anything fails (hook rejection, auth, network, merge conflict), stop and show me the exact
error instead of forcing a half-finished result.
