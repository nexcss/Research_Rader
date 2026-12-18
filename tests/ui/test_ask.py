"""Playwright UI tests for the Ask a Paper page."""
from playwright.sync_api import expect
from conftest import navigate_to

def test_ask_a_paper(browser_page):
    page = browser_page
    # First go to a page that has the Layout sidebar
    page.goto("http://localhost:3000/dashboard")
    page.wait_for_load_state("networkidle")
    navigate_to(page, "Ask a Paper")
    # Verify the page heading is visible
    expect(page.get_by_text("Ask a Paper").first).to_be_visible()
    # Verify a selectbox (paper picker) exists
    expect(page.locator('select').first).to_be_visible()
    # Verify tutor intro appears in the chat
    expect(page.locator('text=TUTOR-AI').first).to_be_visible(timeout=10000)
    # Verify the question text input exists
    question_input = page.locator('input[placeholder*="Ask your tutor any question"]')
    expect(question_input).to_be_visible()

