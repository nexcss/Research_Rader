"""Playwright UI tests for the Pipeline page."""
from playwright.sync_api import expect
from conftest import navigate_to

def test_run_now(browser_page):
    page = browser_page
    navigate_to(page, "Pipeline")
    # Verify the page heading
    expect(page.get_by_text("Run Ingestion").first).to_be_visible()
    # Verify run button exists
    expect(page.get_by_role("button", name="Execute Sequence")).to_be_visible()
