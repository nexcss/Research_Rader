import time
from playwright.sync_api import sync_playwright, expect

def test_pipeline_ui():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print("Navigating to http://localhost:3000/pipeline...")
        page.goto("http://localhost:3000/pipeline")
        page.wait_for_load_state("networkidle")
        
        # Check that the history table has columns
        print("Checking history table...")
        expect(page.get_by_role("heading", name="Run History")).to_be_visible()

        # Check that fake log messages are NOT visible when idle
        print("Verifying no fake log content is present when idle...")
        expect(page.get_by_text("Attention Is All You Need")).not_to_be_visible()
        expect(page.get_by_text("AWAITING NEXT BATCH")).not_to_be_visible()
        
        # Click on Run Ingestion
        print("Clicking 'Execute Sequence' (Run Ingestion)...")
        run_btn = page.get_by_role("button", name="Execute Sequence")
        expect(run_btn).to_be_visible()
        run_btn.click()
        
        # Progress bar should appear
        print("Waiting for progress bar...")
        page.wait_for_selector("text=Executing...", timeout=5000)
        print("Progress bar appeared.")
        
        # Check that active status ticker banner is visible during run
        print("Checking active live stream ticker banner...")
        expect(page.get_by_text("LIVE PIPELINE STREAM:")).to_be_visible()

        # Wait for run completion (ingestion fetches arXiv & S2 & updates DB, up to 180s)
        print("Waiting for progress completion...")
        page.wait_for_selector("button:has-text('Execute Sequence')", timeout=180000)
        print("Run completed and button restored.")

        # Verify history refreshed automatically
        print("Verifying history refreshed automatically...")
        expect(page.locator("table tbody tr").first).to_be_visible()

        # Verify last run result status banner is displayed
        print("Verifying last run result status banner...")
        expect(page.get_by_text("COMPLETED AT:")).to_be_visible()
        
        browser.close()
        print("Test passed successfully!")

if __name__ == "__main__":
    test_pipeline_ui()
