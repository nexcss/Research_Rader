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
        
        # Click on Run Ingestion
        print("Clicking 'Execute Sequence' (Run Ingestion)...")
        # In the React frontend, it's a button with text "Execute Sequence"
        run_btn = page.get_by_role("button", name="Execute Sequence")
        expect(run_btn).to_be_visible()
        run_btn.click()
        
        # The button should be replaced by a progress bar (div with "0% - Executing...")
        print("Waiting for progress bar...")
        # Since the text is dynamically changing, we can wait for something like "Executing..."
        page.wait_for_selector("text=Executing...", timeout=5000)
        print("Progress bar appeared.")
        
        # Let's wait a bit and see if it moves
        time.sleep(3)
        progress_text = page.locator("text=Executing...").inner_text()
        print(f"Current progress text: {progress_text}")
        
        # Click on Repair
        print("Clicking 'Start Repair'...")
        repair_btn = page.get_by_role("button", name="Start Repair")
        expect(repair_btn).to_be_visible()
        repair_btn.click()
        
        # Waiting for repair progress
        print("Waiting for repair progress...")
        page.wait_for_selector("text=Repairing...", timeout=5000)
        print("Repair progress appeared.")
        
        # Wait a bit
        time.sleep(3)
        # Check what the text is now (might be Completed)
        # Check what the text is now (might be Completed)
        repair_text = page.locator("text=Repairing...").first
        if repair_text.is_visible():
            print(f"Current repair text: {repair_text.inner_text()}")
        else:
            print("Repair progress already finished!")
        
        browser.close()
        print("Test passed successfully!")

if __name__ == "__main__":
    test_pipeline_ui()
