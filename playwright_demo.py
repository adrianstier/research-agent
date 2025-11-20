"""
Playwright Demo - Automated interaction with Research Workflow Dashboard
"""
from playwright.sync_api import sync_playwright, expect
import time
import os


def demo_dashboard():
    """Demonstrate the dashboard using Playwright."""

    print("=" * 70)
    print("  PLAYWRIGHT DASHBOARD DEMO")
    print("=" * 70)
    print()

    with sync_playwright() as p:
        # Launch browser in visible mode
        print("1. Launching Chromium browser...")
        browser = p.chromium.launch(
            headless=False,  # Show browser
            slow_mo=1000     # Slow down actions by 1s for visibility
        )

        context = browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = context.new_page()

        # Navigate to dashboard
        print("2. Navigating to http://localhost:8501...")
        try:
            page.goto("http://localhost:8501", wait_until="networkidle", timeout=10000)
        except Exception as e:
            print(f"   ⚠️  Navigation timeout (expected for Streamlit): {e}")
            time.sleep(2)

        print("   ✓ Dashboard loaded")
        print()

        # Create outputs directory
        os.makedirs("outputs", exist_ok=True)

        # Wait for Streamlit to fully load
        time.sleep(3)

        # Take initial screenshot
        print("3. Taking screenshot of main dashboard...")
        page.screenshot(path="outputs/01_dashboard_main.png", full_page=True)
        print("   ✓ Saved: outputs/01_dashboard_main.png")
        print()

        # Check for project selector
        print("4. Looking for project selector...")
        time.sleep(2)

        try:
            # Look for the project in the dropdown
            page.screenshot(path="outputs/02_sidebar.png")
            print("   ✓ Saved: outputs/02_sidebar.png")

            # Try to find and select the demo project
            print("5. Attempting to select demo project...")

            # Streamlit uses custom components, let's try different selectors
            selectors_to_try = [
                "text=Climate Change Impact on Marine Ecosystems",
                "text=demo-project-001",
                "[data-testid='stSelectbox']",
                "div[role='combobox']",
                "select"
            ]

            for selector in selectors_to_try:
                try:
                    element = page.locator(selector).first
                    if element.is_visible(timeout=1000):
                        print(f"   ✓ Found element with selector: {selector}")
                        element.click(timeout=2000)
                        time.sleep(2)
                        break
                except Exception:
                    continue

            page.screenshot(path="outputs/03_after_selection.png", full_page=True)
            print("   ✓ Saved: outputs/03_after_selection.png")
            print()

        except Exception as e:
            print(f"   Note: {e}")

        # Navigate to Overview
        print("6. Looking for Overview button...")
        time.sleep(2)

        try:
            overview_btn = page.get_by_text("Overview", exact=False).first
            if overview_btn.is_visible(timeout=2000):
                print("   ✓ Found Overview button, clicking...")
                overview_btn.click()
                time.sleep(3)
                page.screenshot(path="outputs/04_overview.png", full_page=True)
                print("   ✓ Saved: outputs/04_overview.png")
                print()
        except Exception as e:
            print(f"   Note: {e}")

        # Navigate to Orchestrator
        print("7. Looking for Orchestrator button...")
        time.sleep(2)

        try:
            orch_btn = page.get_by_text("Orchestrator", exact=False).first
            if orch_btn.is_visible(timeout=2000):
                print("   ✓ Found Orchestrator button, clicking...")
                orch_btn.click()
                time.sleep(3)
                page.screenshot(path="outputs/05_orchestrator.png", full_page=True)
                print("   ✓ Saved: outputs/05_orchestrator.png")
                print()
        except Exception as e:
            print(f"   Note: {e}")

        # Navigate to Artifacts
        print("8. Looking for Artifacts button...")
        time.sleep(2)

        try:
            artifacts_btn = page.get_by_text("Artifacts", exact=False).first
            if artifacts_btn.is_visible(timeout=2000):
                print("   ✓ Found Artifacts button, clicking...")
                artifacts_btn.click()
                time.sleep(3)
                page.screenshot(path="outputs/06_artifacts.png", full_page=True)
                print("   ✓ Saved: outputs/06_artifacts.png")
                print()
        except Exception as e:
            print(f"   Note: {e}")

        # Navigate to Agent Interaction
        print("9. Looking for Agent Interaction button...")
        time.sleep(2)

        try:
            agent_btn = page.get_by_text("Agent Interaction", exact=False).first
            if agent_btn.is_visible(timeout=2000):
                print("   ✓ Found Agent Interaction button, clicking...")
                agent_btn.click()
                time.sleep(3)
                page.screenshot(path="outputs/07_agent_interaction.png", full_page=True)
                print("   ✓ Saved: outputs/07_agent_interaction.png")
                print()
        except Exception as e:
            print(f"   Note: {e}")

        # Get page content for debugging
        print("10. Capturing page details...")
        page_content = page.content()
        with open("outputs/page_source.html", "w") as f:
            f.write(page_content)
        print("   ✓ Saved: outputs/page_source.html")
        print()

        # Final full page screenshot
        print("11. Taking final screenshot...")
        page.screenshot(path="outputs/08_final.png", full_page=True)
        print("   ✓ Saved: outputs/08_final.png")
        print()

        # Keep browser open for viewing
        print("=" * 70)
        print("DEMO COMPLETE - Screenshots saved to outputs/")
        print("=" * 70)
        print()
        print("Screenshots captured:")
        print("  1. outputs/01_dashboard_main.png - Initial dashboard")
        print("  2. outputs/02_sidebar.png - Sidebar view")
        print("  3. outputs/03_after_selection.png - After project selection")
        print("  4. outputs/04_overview.png - Overview page")
        print("  5. outputs/05_orchestrator.png - Orchestrator page")
        print("  6. outputs/06_artifacts.png - Artifacts page")
        print("  7. outputs/07_agent_interaction.png - Agent Interaction page")
        print("  8. outputs/08_final.png - Final state")
        print()
        print("Browser will stay open for 15 seconds for inspection...")
        print("(Press Ctrl+C to close immediately)")
        print()

        time.sleep(15)

        browser.close()
        print("✓ Browser closed")


if __name__ == "__main__":
    try:
        demo_dashboard()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user")
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()
