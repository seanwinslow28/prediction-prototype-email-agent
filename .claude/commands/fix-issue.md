---
description: Turn a GitHub issue into a fix + PR on a safe branch (issue → branch → fix → commit → PR)
argument-hint: <issue-number>
allowed-tools: Read, Edit, Bash(git status:*), Bash(git checkout:*), Bash(git add:*), Bash(git commit:*), Bash(git push:*), Bash(git branch:*), Bash(gh issue view:*), Bash(gh pr create:*), Bash(gh pr view:*)
---

Run the issue-driven bug-fix loop for this repo. The user invoked `/fix-issue $1`.

**Goal:** take GitHub issue **#$1**, implement the fix on a safe branch, and open a pull
request that will auto-close the issue when merged. Leave `main` untouched and do NOT merge.

Do this in order, narrating each step briefly so it reads well on a shared screen:

1. **Confirm clean start.** Run `git status --short` and confirm we're on `main`. If the tree
   is dirty or we're on another branch, stop and tell the user rather than guessing.
2. **Read the spec.** `gh issue view $1` (add `--comments` if helpful). Treat the issue text as
   the specification for the change.
3. **Safe branch.** `git checkout -b fix/issue-$1`.
4. **Implement the smallest change** in `index.html` that satisfies the issue. Obey CLAUDE.md:
   one self-contained file, no dependencies, the hit-rate hero stays the hero, it must still
   render. Show the user the `git diff` before committing.
5. **Commit, linking the issue** so it auto-closes on merge. Put `Fixes #$1` on its own line in
   the commit body, e.g.:
   `git commit -am "fix: <short summary>"` with a body line `Fixes #$1`.
6. **Push + open the PR.** `git push -u origin fix/issue-$1` then `gh pr create --fill`.
7. **Report.** Print the PR URL, confirm issue #$1 is still open (it closes when the PR merges),
   and remind the user that merging is the final step they control. Do not merge automatically.

If the user passed a description instead of a number, file it first with `gh issue create`,
then use the new issue number as #$1. If anything fails (e.g. network), stop and explain —
never force a half-finished loop.
