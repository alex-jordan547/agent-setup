---
name: new-feature
description: Choose or verify an isolated checkout for implementation when work can overlap. Use for branch and worktree setup, including T3, Claude Code and Cursor.
---

# Prepare an implementation checkout

1. Check the user’s requested base and the repository instructions. Inspect `git status --short --branch`, `git worktree list` and the relevant open changes. Preserve unrelated edits. Resolve file ownership before touching overlapping work.
2. Keep the assigned checkout and branch when T3, Claude Code, Cursor or the user already supplied one. Do not nest a worktree, reset a branch or move a running task. A thread or delegate that needs isolation uses the harness’s worktree option when created. A scratch folder or read-only investigation needs no new checkout.
3. For an independent, manually managed task needing isolation, prefer the requested base, then the project default branch. Verify the remote with `git remote -v` and its default with `git symbolic-ref --short refs/remotes/origin/HEAD` or `git remote show origin`. Fetch the selected remote branch when available. If there is no remote, use the verified local base. Preserve unpublished dependencies.
4. Only when a new manual worktree is appropriate, follow the project’s directory and branch conventions. Use a unique name and a directory outside the tracked tree. Run `git worktree add -b <branch> <path> <verified-base>`. Never force reuse of an occupied path.
5. Verify the working directory, branch and base commit. Check the project’s runtime, dependencies and environment. Ports and databases may still be shared, so verify the serving process before trusting a test.

Leave harness-managed cleanup to the harness. Remove a manual checkout only when authorized, after confirming no uncommitted or unpublished work would be lost.
