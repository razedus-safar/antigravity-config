---
name: webapp-testing
description: "Automated Playwright web application testing approach and server lifecycle patterns for verifying rendered UIs. Use when running headless Playwright scripts, checking DOM/console/network errors, or taking screenshots. Do NOT use for interactive Chrome DevTools profiling or static code reviews."
license: Complete terms in LICENSE.txt
---

# Web Application Testing

To test local web applications, write native Python Playwright scripts.

**Helper Scripts Available**:
- `scripts/with_server.py` - Manages server lifecycle (supports multiple servers)

**Always run scripts with `--help` first** to see usage. DO NOT read the source until you try running the script first and find that a customized solution is absolutely necessary. These scripts can be very large and thus pollute your context window. They exist to be called directly as black-box scripts rather than ingested into your context window.

## Decision Tree: Choosing Your Approach

```
User task → Is it static HTML?
    ├─ Yes → Read HTML file directly to identify selectors
    │         ├─ Success → Write Playwright script using selectors
    │         └─ Fails/Incomplete → Treat as dynamic (below)
    │
    └─ No (dynamic webapp) → Is the server already running?
        ├─ No → Run: python scripts/with_server.py --help
        │        Then use the helper + write simplified Playwright script
        │
        └─ Yes → Reconnaissance-then-action:
            1. Navigate and wait for networkidle
            2. Take screenshot or inspect DOM
            3. Identify selectors from rendered state
            4. Execute actions with discovered selectors
```

## Example: Using with_server.py

To start a server, run `--help` first, then use the helper:

**Single server:**
```bash
python scripts/with_server.py --server "npm run dev" --port 5173 -- python your_automation.py
```

**Multiple servers (e.g., backend + frontend):**
```bash
python scripts/with_server.py \
  --server "cd backend && python server.py" --port 3000 \
  --server "cd frontend && npm run dev" --port 5173 \
  -- python your_automation.py
```

To create an automation script, include only Playwright logic (servers are managed automatically, including Windows process-tree cleanup) and fail explicitly on console errors, uncaught page exceptions, and 5xx network responses:
```python
import os, tempfile
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    errors, bad_responses = [], []
    page.on('pageerror', lambda e: errors.append(f'pageerror: {e}'))
    page.on('console', lambda m: errors.append(f'console.{m.type}: {m.text}') if m.type == 'error' else None)
    page.on('response', lambda r: bad_responses.append((r.status, r.url)) if r.status >= 500 else None)

    page.goto('http://localhost:5173')
    page.wait_for_load_state('networkidle')
    # ... interactions & assertions
    assert not errors and not bad_responses, f'Errors={errors}, HTTP5xx={bad_responses}'
    browser.close()
```

## Reconnaissance-Then-Action Pattern

1. **Inspect rendered DOM & responsive viewports**:
   ```python
   import os, tempfile
   shot = os.path.join(tempfile.gettempdir(), 'inspect.png')
   page.screenshot(path=shot, full_page=True)
   content = page.content()
   page.locator('button').all()
   ```
   *(Check desktop `1440x900`, tablet `768x1024`, and mobile `390x844` plus `document.documentElement.scrollWidth <= window.innerWidth` for overflow.)*

2. **Identify selectors** from inspection results

3. **Execute actions** using discovered selectors

## Common Pitfall

❌ **Don't** inspect the DOM before waiting for `networkidle` on dynamic apps
✅ **Do** wait for `page.wait_for_load_state('networkidle')` before inspection

## Best Practices

- **Use bundled scripts as black boxes** - To accomplish a task, consider whether one of the scripts available in `scripts/` can help. These scripts handle common, complex workflows reliably without cluttering the context window. Use `--help` to see usage, then invoke directly. 
- Use `sync_playwright()` for synchronous scripts
- Always close the browser when done
- Use descriptive selectors: `text=`, `role=`, CSS selectors, or IDs
- Add appropriate waits: `page.wait_for_selector()` or `page.wait_for_timeout()`

## Reference Files

- **examples/** - Examples showing common patterns:
  - `element_discovery.py` - Discovering buttons, links, and inputs on a page
  - `static_html_automation.py` - Using file:// URLs for local HTML
  - `console_logging.py` - Capturing console logs during automation

## Boundaries (Do NOT Use For)
- Do NOT use for interactive Chrome DevTools MCP traces/debugging (`chrome-devtools-plugin`) or component-level unit tests (`typescript-and-vitest` Browser Mode).

## Output Contract
Deliver strictly in order:
1. **Execution Scope & Command** (target URLs/routes, server startup via `with_server.py`, viewports tested).
2. **Observed Behavioral & Diagnostic Results** (DOM assertions, console error count, failed network status codes, state checks).
3. **Failure Evidence & Artifacts** (exact tracebacks, screenshot paths if captured, and reproduction steps).