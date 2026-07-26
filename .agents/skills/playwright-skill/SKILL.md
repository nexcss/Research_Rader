---
name: playwright-skill
description: >
  End-to-end UI/UX testing and design validation using Playwright. Use for
  writing, running, or debugging browser automation tests against the project's
  Streamlit interface. Triggers on: "playwright", "e2e test", "ui test",
  "browser test", "visual test", "ux test", "screenshot test", "test the ui",
  "test the interface", "automate the browser", or any request to verify,
  validate, or screenshot a running web UI. Also activates for accessibility
  checks (ARIA, keyboard nav, contrast) and interaction flow verification.
  Do NOT use for unit tests, backend logic, or non-browser tasks.
argument-hint: "[screenshot|test|accessibility|flow]"
license: MIT
---

# Playwright Skill — UI/UX Design & Testing

Playwright drives a real browser (Chromium, Firefox, WebKit) to test and
validate the running UI. Every test should mirror real user behaviour: click
what a user clicks, assert what a user sees.

## Setup

Install Playwright (once per project):

```bash
pip install pytest-playwright
playwright install chromium     # minimal; add firefox/webkit if cross-browser needed
```

Tests live in `tests/ui/` alongside the existing `tests/` directory.

## Project context

- **UI framework**: Streamlit (`interface/app.py`), served at `http://localhost:8501` by default.
- **Start the app**: `streamlit run interface/app.py`
- **Test runner**: `pytest tests/ui/ --headed` (drop `--headed` for CI).

## Test structure

```
tests/
  ui/
    conftest.py          # shared fixtures (page, base_url)
    test_layout.py       # visual structure checks
    test_interactions.py # user flows (upload, search, navigate)
    test_accessibility.py# ARIA, keyboard, contrast
```

### conftest.py (canonical fixture)

```python
import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:8501"

@pytest.fixture(scope="session")
def browser_page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.wait_for_load_state("networkidle")
        yield page
        browser.close()
```

## The ladder (UI edition)

Before writing a test, stop at the first rung that holds:

1. **Does this behaviour need a browser test?** Unit test or a Streamlit widget
   assertion may be enough — don't reach for Playwright for what `st.testing`
   covers.
2. **Is this flow already tested?** Check `tests/ui/` first.
3. **Use `page.get_by_*` locators** over CSS selectors — they are stable,
   readable, and accessibility-aware.
4. **Assert the user-visible outcome**, not the DOM implementation detail.
5. **One assertion per logical expectation.** Don't bundle unrelated checks.

## Locator hierarchy (prefer top → bottom)

| Priority | Locator | Example |
|---|---|---|
| 1 | `get_by_role` | `page.get_by_role("button", name="Search")` |
| 2 | `get_by_label` | `page.get_by_label("Query")` |
| 3 | `get_by_text` | `page.get_by_text("No results found")` |
| 4 | `get_by_placeholder` | `page.get_by_placeholder("Enter topic…")` |
| 5 | `data-testid` | `page.get_by_test_id("result-card")` |
| ✗ | CSS / XPath | last resort only, comment why |

## Common patterns

### Screenshot a page state
```python
def test_homepage_screenshot(browser_page):
    browser_page.goto("http://localhost:8501")
    browser_page.wait_for_load_state("networkidle")
    browser_page.screenshot(path="tests/ui/snapshots/homepage.png", full_page=True)
```

### Assert element is visible
```python
def test_search_bar_visible(browser_page):
    expect(browser_page.get_by_role("textbox", name="Search")).to_be_visible()
```

### Simulate a user search flow
```python
def test_search_flow(browser_page):
    page = browser_page
    page.get_by_role("textbox", name="Search").fill("deep learning crops")
    page.get_by_role("button", name="Search").click()
    expect(page.get_by_role("article")).to_have_count_greater_than(0)
```

### Accessibility check (ARIA roles present)
```python
def test_main_landmark_exists(browser_page):
    expect(browser_page.get_by_role("main")).to_be_visible()
```

### Keyboard navigation
```python
def test_tab_to_search(browser_page):
    browser_page.keyboard.press("Tab")
    focused = browser_page.evaluate("document.activeElement.getAttribute('aria-label')")
    assert focused is not None  # something is focusable
```

## Running tests

```bash
# All UI tests (headless)
pytest tests/ui/

# With visible browser (debug)
pytest tests/ui/ --headed --slowmo=500

# Single test file
pytest tests/ui/test_interactions.py -v

# Generate HTML report
pytest tests/ui/ --html=tests/ui/report.html
```

## CI integration

Add to your CI pipeline after `streamlit run interface/app.py &`:

```bash
sleep 3  # wait for Streamlit to boot
pytest tests/ui/ --tb=short
```

## Design validation checklist

When asked to validate UI/UX design, run through:

- [ ] Page loads without errors (console errors = 0)
- [ ] Key interactive elements reachable by keyboard (`Tab` order logical)
- [ ] Buttons have accessible names (visible label or `aria-label`)
- [ ] Color contrast meets WCAG AA (use axe-playwright if needed)
- [ ] Responsive: test at 1280px, 768px, 375px viewports
- [ ] No layout overflow (horizontal scroll at 375px = fail)
- [ ] Loading states are visible (spinners, skeletons)
- [ ] Error states are user-friendly (not stack traces)

## Never skip

- Assertions after every action — don't just click and hope.
- `wait_for_load_state` or `wait_for_selector` before asserting async content.
- Cleanup: close pages/browsers in fixture teardown.
