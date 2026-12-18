"""Playwright UI tests for the Browse Papers page with merged search and actions."""
from playwright.sync_api import expect

def test_browse_papers_and_search(browser_page):
    page = browser_page
    page.goto("http://localhost:3000/papers")
    page.wait_for_load_state("networkidle")
    
    # 1. Verify page heading
    expect(page.get_by_role("heading", name="Papers").first).to_be_visible()
    
    # 2. Verify search input exists
    search_input = page.get_by_placeholder("SEARCH FOR PAPERS, AUTHORS, OR TOPIC…")
    expect(search_input).to_be_visible()
    
    # 3. Test search execution
    search_input.fill("learning")
    page.get_by_role("button", name="Search").click()
    page.wait_for_load_state("networkidle")
    
    # 4. Check paper card has Source link (with target="_blank") and Ask Paper action
    source_link = page.locator("a:has-text('Source')").first
    expect(source_link).to_be_visible()
    expect(source_link).to_have_attribute("target", "_blank")
    
    ask_button = page.locator("button:has-text('Ask Paper')").first
    expect(ask_button).to_be_visible()
    
    import re
    # 5. Clicking Ask Paper navigates to /ask with paper pre-selected
    ask_button.click()
    page.wait_for_load_state("networkidle")
    expect(page).to_have_url(re.compile(r".*/ask"))
    expect(page.get_by_text("AI Tutor Mode")).to_be_visible()

def test_search_route_redirects_to_papers(browser_page):
    page = browser_page
    page.goto("http://localhost:3000/search")
    page.wait_for_load_state("networkidle")
    
    # Route /search must redirect to /papers and not 404
    expect(page).to_have_url("http://localhost:3000/papers")
    expect(page.get_by_role("heading", name="Papers").first).to_be_visible()

