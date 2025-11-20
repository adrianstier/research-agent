"""
Kelp Workflow Dashboard UI Test
Tests the complete workflow through the Streamlit dashboard interface
"""
import asyncio
from playwright.async_api import async_playwright
import time


async def test_kelp_workflow_ui():
    """Test complete kelp research workflow through dashboard UI."""

    print("=" * 80)
    print("KELP WORKFLOW DASHBOARD UI TEST")
    print("=" * 80)
    print()

    async with async_playwright() as p:
        # Launch browser
        print("Step 1: Launching browser...")
        browser = await p.chromium.launch(headless=False, slow_mo=500)
        context = await browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = await context.new_page()

        try:
            # Navigate to dashboard
            print("Step 2: Navigating to dashboard...")
            await page.goto('http://localhost:8501', wait_until='networkidle', timeout=30000)
            await page.wait_for_timeout(3000)

            # Take screenshot of initial state
            await page.screenshot(path='screenshots/kelp_01_initial.png', full_page=True)
            print("  ✓ Screenshot: kelp_01_initial.png")

            # Click on "New Project" in sidebar
            print("\nStep 3: Creating new project...")
            try:
                # Wait for sidebar to load
                await page.wait_for_selector('text=New Project', timeout=10000)
                await page.click('text=New Project')
                await page.wait_for_timeout(2000)

                await page.screenshot(path='screenshots/kelp_02_new_project_page.png', full_page=True)
                print("  ✓ Screenshot: kelp_02_new_project_page.png")
            except Exception as e:
                print(f"  ⚠ Could not navigate to New Project: {e}")

            # Fill in project details
            print("\nStep 4: Filling in project details...")
            try:
                # Find and fill project title
                title_input = await page.query_selector('input[aria-label="Project Title"]')
                if not title_input:
                    # Try alternative selectors
                    inputs = await page.query_selector_all('input[type="text"]')
                    if len(inputs) >= 2:
                        title_input = inputs[0]
                        id_input = inputs[1]

                if title_input:
                    await title_input.fill('Kelp Forest Ecosystem Dynamics - UI Test')
                    print("  ✓ Filled project title")

                    # Fill project ID
                    id_input = await page.query_selector('input[aria-label="Project ID"]')
                    if not id_input:
                        inputs = await page.query_selector_all('input[type="text"]')
                        if len(inputs) >= 2:
                            id_input = inputs[1]

                    if id_input:
                        await id_input.fill('kelp-ui-test-2024')
                        print("  ✓ Filled project ID")

                # Fill project brief in textarea
                brief_text = """# Research Project Brief

## 1. Project Title
Sea Urchin Predation Effects on Kelp Forest Recovery

## 2. Umbrella Question
How does sea urchin population density affect kelp forest ecosystem recovery after disturbance?

## 3. Nested Questions
- Q1: Does urchin density negatively affect kelp recovery?
  - H1: Higher urchin density reduces kelp regrowth rates
- Q2: Does sea otter presence mitigate urchin impacts?
  - H2: Sites with otters show faster kelp recovery

## 4. System & Concepts
- Focal system: Temperate kelp forests (Pacific Northwest)
- Key taxa: Giant kelp, purple sea urchins, sea otters
- Scales: 15 sites over 4 years (2020-2024)
"""

                textarea = await page.query_selector('textarea')
                if textarea:
                    await textarea.fill(brief_text)
                    print("  ✓ Filled project brief")

                await page.wait_for_timeout(1000)
                await page.screenshot(path='screenshots/kelp_03_project_filled.png', full_page=True)
                print("  ✓ Screenshot: kelp_03_project_filled.png")

                # Click Create Project button
                print("\nStep 5: Creating project...")
                create_button = await page.query_selector('button:has-text("Create Project")')
                if create_button:
                    await create_button.click()
                    await page.wait_for_timeout(3000)
                    print("  ✓ Clicked Create Project")

                    await page.screenshot(path='screenshots/kelp_04_project_created.png', full_page=True)
                    print("  ✓ Screenshot: kelp_04_project_created.png")
                else:
                    print("  ⚠ Create Project button not found")

            except Exception as e:
                print(f"  ⚠ Error filling form: {e}")

            # Navigate to Agent Interaction
            print("\nStep 6: Navigating to Agent Interaction...")
            try:
                await page.click('text=Agent Interaction')
                await page.wait_for_timeout(2000)

                await page.screenshot(path='screenshots/kelp_05_agent_interaction.png', full_page=True)
                print("  ✓ Screenshot: kelp_05_agent_interaction.png")
            except Exception as e:
                print(f"  ⚠ Could not navigate to Agent Interaction: {e}")

            # Select Research PRD Agent
            print("\nStep 7: Selecting Research PRD Agent...")
            try:
                # Find the agent dropdown/selectbox
                selectbox = await page.query_selector('select')
                if selectbox:
                    await selectbox.select_option(label='Research PRD Agent')
                    await page.wait_for_timeout(1000)
                    print("  ✓ Selected Research PRD Agent")

                    await page.screenshot(path='screenshots/kelp_06_prd_selected.png', full_page=True)
                    print("  ✓ Screenshot: kelp_06_prd_selected.png")
                else:
                    print("  ⚠ Agent selector not found")
            except Exception as e:
                print(f"  ⚠ Error selecting agent: {e}")

            # Fill in agent inputs
            print("\nStep 8: Filling agent inputs...")
            try:
                # Find data dictionary input
                textareas = await page.query_selector_all('textarea')
                if len(textareas) >= 1:
                    # First textarea should be data_dictionary
                    await textareas[0].fill('kelp_density: stems per m²; urchin_density: individuals per m²; otter_present: binary (0/1)')
                    print("  ✓ Filled data dictionary")
                    await page.wait_for_timeout(1000)

                    await page.screenshot(path='screenshots/kelp_07_inputs_filled.png', full_page=True)
                    print("  ✓ Screenshot: kelp_07_inputs_filled.png")
            except Exception as e:
                print(f"  ⚠ Error filling inputs: {e}")

            # Execute agent
            print("\nStep 9: Executing Research PRD Agent...")
            print("  ⏳ This will make a real API call to Claude (may take 30-60 seconds)...")
            try:
                execute_button = await page.query_selector('button:has-text("Execute Agent")')
                if execute_button:
                    await execute_button.click()
                    print("  ✓ Clicked Execute Agent")

                    # Wait for execution (with timeout)
                    await page.wait_for_timeout(2000)
                    await page.screenshot(path='screenshots/kelp_08_executing.png', full_page=True)
                    print("  ✓ Screenshot: kelp_08_executing.png")

                    # Wait for completion (up to 90 seconds)
                    print("  ⏳ Waiting for agent execution to complete...")
                    for i in range(18):  # 18 * 5 seconds = 90 seconds max
                        await page.wait_for_timeout(5000)

                        # Check if we see success message or output
                        content = await page.content()
                        if 'successfully' in content.lower() or 'research_prd' in content.lower():
                            print("  ✓ Agent execution completed!")
                            break

                        if (i + 1) % 3 == 0:
                            print(f"    Still executing... ({(i+1)*5} seconds elapsed)")

                    await page.screenshot(path='screenshots/kelp_09_completed.png', full_page=True)
                    print("  ✓ Screenshot: kelp_09_completed.png")
                else:
                    print("  ⚠ Execute Agent button not found")
            except Exception as e:
                print(f"  ⚠ Error executing agent: {e}")

            # Navigate to Artifacts to verify output
            print("\nStep 10: Checking artifacts...")
            try:
                await page.click('text=Artifacts')
                await page.wait_for_timeout(2000)

                await page.screenshot(path='screenshots/kelp_10_artifacts.png', full_page=True)
                print("  ✓ Screenshot: kelp_10_artifacts.png")

                # Check if artifacts were created
                content = await page.content()
                if 'research_prd' in content.lower():
                    print("  ✓ Research PRD artifact found!")
                else:
                    print("  ⚠ No artifacts found - agent may still be executing")
            except Exception as e:
                print(f"  ⚠ Error checking artifacts: {e}")

            # Keep browser open for manual inspection
            print("\n" + "=" * 80)
            print("TEST COMPLETE")
            print("=" * 80)
            print("\nBrowser will remain open for 30 seconds for manual inspection...")
            print("Screenshots saved to screenshots/ directory")
            print("\nGenerated screenshots:")
            for i in range(1, 11):
                print(f"  - kelp_{i:02d}_*.png")

            await page.wait_for_timeout(30000)

        except Exception as e:
            print(f"\n✗ ERROR: {e}")
            import traceback
            traceback.print_exc()

            # Take error screenshot
            try:
                await page.screenshot(path='screenshots/kelp_error.png', full_page=True)
                print("  Error screenshot saved: kelp_error.png")
            except:
                pass

        finally:
            await browser.close()
            print("\n✓ Browser closed")


if __name__ == "__main__":
    print("Starting Kelp Workflow Dashboard UI Test...")
    print("Make sure the dashboard is running at http://localhost:8501")
    print()

    # Create screenshots directory
    import os
    os.makedirs('screenshots', exist_ok=True)

    # Run the test
    asyncio.run(test_kelp_workflow_ui())
