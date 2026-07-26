import pytest
from playwright.sync_api import expect

def test_dashboard_loads(browser_page):
    browser_page.goto("http://localhost:3000/dashboard")
    browser_page.wait_for_load_state("networkidle")
    expect(browser_page.get_by_role("heading", name="SYSTEM.OVERVIEW")).to_be_visible(timeout=10000)
    expect(browser_page.get_by_text("Total Papers")).to_be_visible()
    expect(browser_page.get_by_text("System Health")).to_be_visible()
    
    # Check for the newly added link from the dashboard.md prototype
    expect(browser_page.get_by_role("link", name="View Logs")).to_be_visible()

def test_sidebar_navigation(browser_page):
    # Check that the sidebar contains the updated New Analysis button
    expect(browser_page.get_by_role("link", name="New Analysis")).to_be_visible()
    expect(browser_page.get_by_role("link", name="dashboard Dashboard")).to_be_visible()
    expect(browser_page.get_by_role("link", name="description Papers")).to_be_visible()
