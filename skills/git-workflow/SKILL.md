---
name: git-workflow
description: "Git release workflow skill for Conventional Commits 1.0.0 messages, pre-commit secret checks, and reviewer-ready PR summaries. Use when staging commits, writing commit messages, opening PRs, or summarizing diffs. Do NOT use for refactoring code, editing CI workflows, or deciding branch merge/cleanup strategy (use superpowers:finishing-a-development-branch)."
---

# Git Delivery & Release Workflow

Atomic Conventional Commits, secret-safe staging checks, and reviewer-ready PR summaries. *(For branch integration/cleanup strategy after completion, use `superpowers:finishing-a-development-branch`.)*

---

## 1. Pre-Commit Safety & Conventional Commits (1.0.0)

1. **Inspect Diff & Check for Secrets First:**
   ```powershell
   git status -sb
   git diff --staged --stat
   git diff --staged | Select-String -Pattern "sk_live|AKIA|BEGIN PRIVATE KEY|password\s*=|secret\s*="
   ```
   Never commit `.env`, private keys, tokens, or unrelated user changes. Never bypass failing hooks (`--no-verify`) or force-push shared/protected branches without explicit approval (use `--force-with-lease` only on isolated feature branches).
2. **Split Mixed Changes:** Stage coherent atomic commits rather than bundling unrelated edits into a vague `chore` commit.
3. **Format (`<type>(<optional scope>)[!]: <imperative subject>` <= 72 chars):**
   - `feat` (user-visible feature), `fix` (user-visible bugfix), `refactor` (behavior-preserving), `perf`, `docs`, `test`, `build`, `ci`, `style`, `chore`, `revert`.
   - Inspect recent style via `git log --oneline -n 15`. Lowercase after colon, no trailing period. Add `BREAKING CHANGE:` in footer or link issues (`Closes #123`).
   - Verify final message matches regex: `^(feat|fix|refactor|docs|test|build|ci|chore|style|perf|revert)(\(.+\))?!?: .+`.

---

## 2. Pull Request Summary Workflow

Collect real change evidence first via `git log main..HEAD --oneline` and `git diff main...HEAD --stat` (never summarize from memory).
- **Large diffs (> 800 lines):** Prepend a short `Review Order` naming critical files first.
- **High-risk changes:** Call out DB migrations, auth/permission changes, API breaking changes (`BREAKING CHANGE` banner), or deletions at the top.
- **Dependencies:** Keep concise (**What** + changelog/CVE rationale + lockfile/test verification).

```markdown
## What
1–2 sentences on user-visible outcome.

## Why
Resolves #<issue-number>. Context and problem solved.

## Key Decisions & Trade-offs
- Non-obvious architecture choice or rejected alternative

## Verification & Testing
- Exact command run (`npm test` -> passed count) and remaining gaps

## Risk & Rollback
- Risk Level: Low / Medium / High
- Rollback: `git revert <SHA>` (plus migration rollback note if applicable)
```

## Output Contract
Deliver strictly in order:
1. **Observed Diff & Secret Scan Basis** (`git diff --staged --stat`, secret scan clean/flagged, recent commit style).
2. **Commit Message or PR Description** (Conventional Commit `<= 72` chars or concise `What`/`Why`/`Decisions`/`Verification`/`Risk & Rollback` template).
3. **High-Risk & Safety Callouts** (migrations, auth, breaking changes, or unrun checks).
