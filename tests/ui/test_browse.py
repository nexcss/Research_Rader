"""Playwright UI tests for the Browse Papers page."""
from playwright.sync_api import expect
from conftest import navigate_to

def test_browse_papers(browser_page):
    page = browser_page
    navigate_to(page, "Papers")
    # Verify the page heading
    expect(page.get_by_role("heading", name="Papers").first).to_be_visible()
    # Verify a text input exists (filter/search bar)
    search_input = page.locator('input[type="text"]').first
    expect(search_input).to_be_visible()
