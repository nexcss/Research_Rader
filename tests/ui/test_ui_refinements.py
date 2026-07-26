from playwright.sync_api import expect

def test_dashboard_no_live_feed(browser_page):
    page = browser_page
    page.goto("http://localhost:3000/dashboard")
    page.wait_for_load_state("networkidle")
    
    # Check that "LIVE_FEED" is not in the header
    expect(page.get_by_text("LIVE_FEED")).to_have_count(0)
    # Check that v4.2.0 is still there
    expect(page.get_by_text("v4.2.0")).to_have_count(1)

def test_upload_page_last_run(browser_page):
    page = browser_page
    page.goto("http://localhost:3000/upload")
    page.wait_for_load_state("networkidle")
    
    # Check that "Last Pipeline Run" is visible
    expect(page.get_by_text("Last Pipeline Run")).to_be_visible()

def test_papers_list_filters(browser_page):
    page = browser_page
    page.goto("http://localhost:3000/papers")
    page.wait_for_load_state("networkidle")
    
    # Check that the select dropdowns exist
    # There should be two comboboxes (select elements)
    comboboxes = page.get_by_role("combobox")
    expect(comboboxes).to_have_count(2)
    
    # The first one should have "All Categories" selected by default
    expect(comboboxes.nth(0)).to_have_value("ALL")
    # The second one should have "All Statuses" selected by default
    expect(comboboxes.nth(1)).to_have_value("ALL")
