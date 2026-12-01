# Repository maintenance

This repository contains teaching materials organized by academic year.

## Branch and worktree structure

Use the following naming convention:

- `main` — current teaching materials; this is the only branch pushed to GitHub.
- `YY-YY` — archived academic year, e.g. `25-26`, `26-27`.
- Each archived branch should have a corresponding Git worktree with the same name.

Expected directory structure:

```text
dydaktyka.git/
├── main/
├── 24-25/
├── 25-26/
└── ...
```

Archived yearly branches are **local archives only**. Never push them to `origin` unless explicitly instructed.

## Annual backup and refresh

When asked to **archive the current academic year**, **make the annual backup**, **start a new academic year**, or equivalent, follow this procedure.

Assume the year being archived is `YY-YY`.

### 1. Verify repository state

Work from the `main` worktree.

Run:

```bash
git status
git branch -vv
git worktree list
```

Do not proceed if `main` contains uncommitted changes. Ask the user what to do with them.

### 2. Create the yearly archive

Create a local branch from the current `main`:

```bash
git branch YY-YY
```

Do **not** push this branch to `origin`.

Create its worktree next to `main`:

```bash
git worktree add ../YY-YY YY-YY
```

Verify:

```bash
git worktree list
```

The archived worktree must preserve the complete Git history up to this point.

### 3. Refresh `main`

The archived `YY-YY` branch now preserves the old history.

Create a new root history for `main`, while preserving the current files:

```bash
git switch --orphan fresh-main
git restore --source=YY-YY -- .
git add -A
git commit -m "init"
git branch -M main
```

Verify:

```bash
git status
git log --oneline
```

`main` should now:

- contain the same files as the archived year;
- have a clean working tree;
- contain exactly one commit named `init`;
- have no parent history.

### 4. Update GitHub

Only after verification, update the remote `main`:

```bash
git push --force-with-lease -u origin main
```

Never push `YY-YY`.

## Safety rules

- Never delete an existing yearly archive without explicit user approval.
- Never overwrite an existing `YY-YY` branch or worktree.
- Never push archived yearly branches to GitHub unless explicitly requested.
- Never force-push anything except `main` as part of the annual refresh procedure.
- Before rewriting `main`, verify that the yearly archive exists and points to the pre-refresh state.
- If there are uncommitted changes, conflicts, unexpected branches/worktrees, or the repository state differs from this document, stop and explain the discrepancy before making destructive changes.
- Prefer `git worktree remove` over manually deleting worktree directories.

## Naming convention

Academic years use two-digit years separated by a hyphen:

```text
24-25
25-26
26-27
27-28
```

Do not use forms such as:

```text
2025_26
2026/2027
year/2026-27
```

The worktree directory name should match the branch name exactly.
