"""
Playwright test script for Research Workflow Dashboard
"""
from playwright.sync_api import sync_playwright
import time


def test_dashboard():
    """Test and interact with the dashboard."""

    with sync_playwright() as p:
        # Launch browser
        print("Launching browser...")
        browser = p.chromium.launch(headless=False)  # headless=False to see it
        page = browser.new_page()

        # Navigate to dashboard
        print("Navigating to dashboard at http://localhost:8501...")
        page.goto("http://localhost:8501", wait_until="networkidle")

        # Wait for page to load
        time.sleep(3)

        # Take screenshot
        print("Taking screenshot of main page...")
        page.screenshot(path="outputs/dashboard_main.png")

        # Try to find and click "New Project" button
        try:
            print("Looking for 'New Project' button...")
            new_project_btn = page.get_by_text("New Project")

            if new_project_btn:
                print("Found 'New Project' button, clicking...")
                new_project_btn.click()
                time.sleep(2)

                # Take screenshot of form
                page.screenshot(path="outputs/new_project_form.png")
                print("Screenshot saved: outputs/new_project_form.png")

                # Fill in the form
                print("Filling in project form...")

                # Try to find input fields
                inputs = page.locator("input[type='text']").all()
                print(f"Found {len(inputs)} text inputs")

                if len(inputs) >= 2:
                    # Fill project title
                    inputs[0].fill("Test Research Project")
                    time.sleep(0.5)

                    # Fill project ID
                    inputs[1].fill("test-project-001")
                    time.sleep(0.5)

                # Look for textareas
                textareas = page.locator("textarea").all()
                print(f"Found {len(textareas)} textareas")

                if len(textareas) >= 1:
                    textareas[0].fill("How does climate change affect marine ecosystems?")
                    time.sleep(0.5)

                # Take screenshot of filled form
                page.screenshot(path="outputs/filled_form.png")
                print("Screenshot saved: outputs/filled_form.png")

                # Try to find and click Create Project button
                create_btn = page.get_by_text("Create Project")
                if create_btn:
                    print("Found 'Create Project' button, clicking...")
                    create_btn.click()
                    time.sleep(3)

                    # Take screenshot of created project
                    page.screenshot(path="outputs/project_created.png")
                    print("Screenshot saved: outputs/project_created.png")

        except Exception as e:
            print(f"Error during interaction: {e}")
            page.screenshot(path="outputs/error_screenshot.png")

        # Get page content
        print("\nPage title:", page.title())

        # Keep browser open for a bit
        print("\nBrowser will stay open for 10 seconds...")
        time.sleep(10)

        browser.close()
        print("Test complete!")


if __name__ == "__main__":
    test_dashboard()
