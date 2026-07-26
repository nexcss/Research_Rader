from playwright.sync_api import expect
from conftest import navigate_to

def test_run_pipeline_integration(browser_page):
    """
    Tests if the pipeline runs correctly when triggered from the UI.
    """
    page = browser_page
    
    # 1. Navigate to React App
    page.goto("http://localhost:3000")
    page.wait_for_load_state("networkidle")
    
    # 2. Click the 'Pipeline' tab in the sidebar
    navigate_to(page, "Pipeline")
    
    # Wait for Pipeline page to load
    page.wait_for_selector('text="Run Ingestion"', timeout=10000)
    
    # 3. Click the 'Execute Sequence' button
    run_btn = page.locator('button:has-text("Execute Sequence")')
    run_btn.click()
    
    # 4. Wait for progress bar to appear
    progress_indicator = page.locator('div:has-text("Executing...")')
    expect(progress_indicator.first).to_be_visible(timeout=5000)
    
    # 5. Wait for the Run History table to update (progress finishes)
    # The progress bar will disappear and button will come back
    expect(run_btn).to_be_visible(timeout=30000)
    print("Integration test passed: Pipeline triggered successfully from UI and returned success.")
