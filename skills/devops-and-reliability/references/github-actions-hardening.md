# GitHub Actions Hardening & Pipeline Templates

## 1. Least-Privilege PR Quality Gate Template

```yaml
name: CI Quality Gates

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: ci-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}

jobs:
  verify:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - name: Checkout repository
        uses: actions/checkout@<pinned-40-char-sha> # Verify current SHA before committing

      - name: Setup Node.js
        uses: actions/setup-node@<pinned-40-char-sha>
        with:
          node-version-file: ".nvmrc"
          cache: "npm"

      - name: Install dependencies (frozen lockfile)
        run: npm ci --ignore-scripts

      - name: Lint and Typecheck
        run: |
          npm run lint
          npm run typecheck

      - name: Run Tests and Build
        run: |
          npm test
          npm run build
```

## 2. Supply-Chain & Deployment Checklist
- [ ] Top-level `permissions: contents: read` declared explicitly.
- [ ] All third-party actions pinned to full 40-char commit SHAs (not `@main` or mutable tags).
- [ ] `npm ci`, `pnpm install --frozen-lockfile`, or `uv sync --locked` enforced (no floating installs).
- [ ] Untrusted PR inputs (`github.event.pull_request.title`, branch names, commit messages) never interpolated directly inside `run:` shell strings — pass via `env:`.
- [ ] Production environment requires explicit manual reviewer approval in GitHub Environments.
- [ ] Deployment job disables `cancel-in-progress` to avoid half-applied infrastructure/migrations.
