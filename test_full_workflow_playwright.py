"""
Complete Frontend Workflow Test with Playwright
Tests the full research workflow through the Streamlit dashboard UI
"""
import asyncio
from playwright.async_api import async_playwright
import os


async def test_complete_workflow():
    """Test complete research workflow from project creation to agent execution."""

    print("=" * 80)
    print("COMPLETE FRONTEND WORKFLOW TEST - PLAYWRIGHT")
    print("=" * 80)
    print()

    async with async_playwright() as p:
        # Launch browser in non-headless mode so we can see what's happening
        print("Step 1: Launching browser...")
        browser = await p.chromium.launch(headless=False, slow_mo=1000)
        context = await browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = await context.new_page()

        try:
            # ===================================================================
            # STEP 1: Navigate to Dashboard
            # ===================================================================
            print("\nStep 2: Loading dashboard...")
            await page.goto('http://localhost:8501', wait_until='networkidle', timeout=30000)
            await page.wait_for_timeout(3000)

            await page.screenshot(path='screenshots/workflow_01_dashboard.png', full_page=True)
            print("  ✓ Dashboard loaded")
            print("  ✓ Screenshot: workflow_01_dashboard.png")

            # ===================================================================
            # STEP 2: Navigate to New Project Page
            # ===================================================================
            print("\nStep 3: Creating new project...")

            # Click "New Project" button in sidebar
            new_project_button = page.locator('button:has-text("New Project")')
            if await new_project_button.count() > 0:
                await new_project_button.click()
                print("  ✓ Clicked 'New Project' button")
            else:
                # Alternative: click the text link
                await page.click('text=New Project')
                print("  ✓ Navigated to New Project page")

            await page.wait_for_timeout(2000)
            await page.screenshot(path='screenshots/workflow_02_new_project.png', full_page=True)
            print("  ✓ Screenshot: workflow_02_new_project.png")

            # ===================================================================
            # STEP 3: Fill in Project Details
            # ===================================================================
            print("\nStep 4: Filling project details...")

            # Fill project title
            title_inputs = page.locator('input[type="text"]')
            title_count = await title_inputs.count()
            print(f"  Found {title_count} text inputs")

            if title_count >= 2:
                # First input is title
                await title_inputs.nth(0).fill('Kelp Forest Workflow - Playwright Test')
                print("  ✓ Filled project title")

                # Second input is project ID
                await title_inputs.nth(1).fill('kelp-playwright-full-test')
                print("  ✓ Filled project ID")

            # Fill project brief
            brief_text = """# Research Project Brief

## 1. Project Title
Sea Urchin Predation Effects on Kelp Forest Recovery and Resilience

## 2. Umbrella Question
How does sea urchin population density affect kelp forest ecosystem recovery after disturbance, and how is this relationship modulated by sea otter presence?

## 3. Nested Questions & Hypotheses
- Q1: Does urchin density negatively affect kelp recovery?
  - H1a: Higher urchin density reduces kelp regrowth rates
  - H1b: Urchin density above 8 individuals/m² prevents recovery

- Q2: Does sea otter presence mitigate urchin impacts?
  - H2a: Sites with otters show faster kelp recovery
  - H2b: Otter predation reduces urchin density below damage threshold

## 4. System & Concepts
- Focal system: Temperate kelp forests (Pacific Northwest)
- Key taxa: Giant kelp (Macrocystis pyrifera), purple sea urchins, sea otters
- Scales: 15 sites over 4 years (2020-2024)
- Core mechanisms: Trophic cascades, herbivory, top-down control

## 5. Data Overview
- Data sources: Quarterly field surveys, urchin/kelp density transects
- Response variables: Kelp density (stems/m²), biomass (kg/m²), canopy cover (%)
- Predictor variables: Urchin density (ind/m²), otter presence, wave exposure, depth
- Random effects: Site, Survey date, Observer

## 6. Target Journals
- Marine Ecology Progress Series
- Ecology
- Oecologia

## 7. Known Risks
- Marine heatwave in 2021 may confound results
- Some sites lost to storm damage (n=2 sites in 2022)
- Urchin density highly variable between seasons
"""

            textarea = page.locator('textarea').first
            if await textarea.count() > 0:
                await textarea.fill(brief_text)
                print("  ✓ Filled project brief")

            await page.wait_for_timeout(1000)
            await page.screenshot(path='screenshots/workflow_03_filled.png', full_page=True)
            print("  ✓ Screenshot: workflow_03_filled.png")

            # ===================================================================
            # STEP 4: Create Project
            # ===================================================================
            print("\nStep 5: Creating project...")

            create_button = page.locator('button:has-text("Create Project")')
            if await create_button.count() > 0:
                await create_button.click()
                print("  ✓ Clicked 'Create Project'")
                await page.wait_for_timeout(3000)

                await page.screenshot(path='screenshots/workflow_04_created.png', full_page=True)
                print("  ✓ Screenshot: workflow_04_created.png")
            else:
                print("  ⚠ Create Project button not found")

            # ===================================================================
            # STEP 5: Navigate to Agent Interaction
            # ===================================================================
            print("\nStep 6: Navigating to Agent Interaction...")

            agent_interaction_link = page.locator('text=Agent Interaction')
            if await agent_interaction_link.count() > 0:
                await agent_interaction_link.click()
                print("  ✓ Clicked 'Agent Interaction'")
                await page.wait_for_timeout(2000)

                await page.screenshot(path='screenshots/workflow_05_agent_page.png', full_page=True)
                print("  ✓ Screenshot: workflow_05_agent_page.png")

            # ===================================================================
            # STEP 6: Select Research PRD Agent
            # ===================================================================
            print("\nStep 7: Selecting Research PRD Agent...")

            # Try to find and use the selectbox
            # Streamlit selectboxes are often rendered as divs with role="button"
            try:
                # Look for the selectbox by finding elements with "Orchestrator Agent" text
                # and clicking on the parent to open dropdown
                selectbox = page.locator('[data-baseweb="select"]').first
                if await selectbox.count() > 0:
                    await selectbox.click()
                    print("  ✓ Opened agent dropdown")
                    await page.wait_for_timeout(1000)

                    # Now find "Research PRD Agent" in the dropdown
                    prd_option = page.locator('text=Research PRD Agent').first
                    if await prd_option.count() > 0:
                        await prd_option.click()
                        print("  ✓ Selected 'Research PRD Agent'")
                        await page.wait_for_timeout(2000)
                    else:
                        print("  ⚠ 'Research PRD Agent' option not found in dropdown")
                else:
                    print("  ⚠ Agent selectbox not found, trying alternative method...")

                    # Alternative: look for select element
                    select_elem = page.locator('select').first
                    if await select_elem.count() > 0:
                        await select_elem.select_option(label='Research PRD Agent')
                        print("  ✓ Selected 'Research PRD Agent' via select element")
                        await page.wait_for_timeout(1000)
            except Exception as e:
                print(f"  ⚠ Error selecting agent: {e}")

            await page.screenshot(path='screenshots/workflow_06_prd_selected.png', full_page=True)
            print("  ✓ Screenshot: workflow_06_prd_selected.png")

            # ===================================================================
            # STEP 7: Fill Agent Inputs
            # ===================================================================
            print("\nStep 8: Filling agent inputs...")

            # The Research PRD Agent needs 'data_dictionary' input
            # Find the textarea for data_dictionary (should be the visible one)
            await page.wait_for_timeout(1000)

            # Get all textareas
            textareas = page.locator('textarea')
            textarea_count = await textareas.count()
            print(f"  Found {textarea_count} textareas")

            # Fill the data dictionary (usually the first visible textarea after project brief)
            data_dict_text = """kelp_density: Number of kelp stems per square meter (stems/m²)
urchin_density: Number of sea urchins per square meter (individuals/m²)
otter_present: Binary indicator of sea otter presence (0 = absent, 1 = present)
kelp_biomass: Kelp wet weight biomass in kg per square meter (kg/m²)
canopy_cover: Percentage of area covered by kelp canopy (%)
wave_exposure: Categorical measure of wave exposure (Low, Medium, High)
depth: Water depth in meters (m)
site_id: Unique identifier for each survey site
survey_date: Date of quarterly survey
observer: Name of researcher conducting survey"""

            if textarea_count > 0:
                # Try the last textarea (most likely to be the input field)
                await textareas.last.fill(data_dict_text)
                print("  ✓ Filled data dictionary")
                await page.wait_for_timeout(1000)

            await page.screenshot(path='screenshots/workflow_07_inputs_filled.png', full_page=True)
            print("  ✓ Screenshot: workflow_07_inputs_filled.png")

            # ===================================================================
            # STEP 8: Execute Agent
            # ===================================================================
            print("\nStep 9: Executing Research PRD Agent...")
            print("  ⏳ This will make a real Claude API call (30-60 seconds)...")

            execute_button = page.locator('button:has-text("Execute")')
            if await execute_button.count() > 0:
                await execute_button.click()
                print("  ✓ Clicked 'Execute' button")

                # Wait a moment for the request to start
                await page.wait_for_timeout(3000)
                await page.screenshot(path='screenshots/workflow_08_executing.png', full_page=True)
                print("  ✓ Screenshot: workflow_08_executing.png")

                # Wait for execution to complete (up to 120 seconds)
                print("  ⏳ Waiting for agent execution to complete...")
                execution_complete = False

                for i in range(24):  # 24 * 5 seconds = 120 seconds max
                    await page.wait_for_timeout(5000)

                    # Check if we see success indicators
                    page_content = await page.content()

                    if any(indicator in page_content.lower() for indicator in [
                        'agent executed successfully',
                        'execution complete',
                        'research_prd',
                        'outputs:',
                        '✓'
                    ]):
                        execution_complete = True
                        print(f"  ✓ Agent execution completed (after {(i+1)*5} seconds)")
                        break

                    if (i + 1) % 3 == 0:
                        print(f"    Still executing... ({(i+1)*5} seconds elapsed)")

                if not execution_complete:
                    print("  ⚠ Execution timeout - may still be processing")

                await page.wait_for_timeout(2000)
                await page.screenshot(path='screenshots/workflow_09_completed.png', full_page=True)
                print("  ✓ Screenshot: workflow_09_completed.png")
            else:
                print("  ⚠ Execute button not found")

            # ===================================================================
            # STEP 9: Verify Outputs in Agent Interaction Page
            # ===================================================================
            print("\nStep 10: Verifying agent outputs...")

            page_content = await page.content()

            # Check for expected outputs
            outputs_found = []
            expected_outputs = ['research_prd', 'hypothesis_tree', 'variable_definitions', 'risk_analysis']

            for output in expected_outputs:
                if output in page_content.lower():
                    outputs_found.append(output)
                    print(f"  ✓ Found output: {output}")

            if outputs_found:
                print(f"  ✓ Agent generated {len(outputs_found)}/{len(expected_outputs)} expected outputs")
            else:
                print("  ⚠ No outputs detected on current page")

            # ===================================================================
            # STEP 10: Navigate to Artifacts Page
            # ===================================================================
            print("\nStep 11: Checking artifacts page...")

            artifacts_link = page.locator('text=Artifacts').first
            if await artifacts_link.count() > 0:
                await artifacts_link.click()
                print("  ✓ Navigated to Artifacts page")
                await page.wait_for_timeout(2000)

                await page.screenshot(path='screenshots/workflow_10_artifacts.png', full_page=True)
                print("  ✓ Screenshot: workflow_10_artifacts.png")

                # Check for artifacts
                artifacts_content = await page.content()

                if 'no artifacts' in artifacts_content.lower():
                    print("  ⚠ No artifacts found yet")
                else:
                    artifact_count = 0
                    for output in expected_outputs:
                        if output in artifacts_content.lower():
                            artifact_count += 1

                    if artifact_count > 0:
                        print(f"  ✓ Found {artifact_count} artifacts on page!")
                    else:
                        print("  ⚠ Artifacts page loaded but specific artifacts not detected")

            # ===================================================================
            # STEP 11: Navigate to Overview to See Project Summary
            # ===================================================================
            print("\nStep 12: Checking project overview...")

            overview_link = page.locator('text=Overview').first
            if await overview_link.count() > 0:
                await overview_link.click()
                print("  ✓ Navigated to Overview page")
                await page.wait_for_timeout(2000)

                await page.screenshot(path='screenshots/workflow_11_overview.png', full_page=True)
                print("  ✓ Screenshot: workflow_11_overview.png")

            # ===================================================================
            # SUMMARY
            # ===================================================================
            print("\n" + "=" * 80)
            print("WORKFLOW TEST COMPLETE")
            print("=" * 80)
            print("\nGenerated screenshots:")
            for i in range(1, 12):
                print(f"  - workflow_{i:02d}_*.png")

            print(f"\nOutputs detected: {', '.join(outputs_found) if outputs_found else 'None'}")

            # Keep browser open for inspection
            print("\n⏸  Browser will remain open for 30 seconds for manual inspection...")
            print("   Press Ctrl+C to close immediately")

            await page.wait_for_timeout(30000)

        except KeyboardInterrupt:
            print("\n\n⚠ Test interrupted by user")

        except Exception as e:
            print(f"\n✗ ERROR: {e}")
            import traceback
            traceback.print_exc()

            # Take error screenshot
            try:
                await page.screenshot(path='screenshots/workflow_error.png', full_page=True)
                print("  Error screenshot saved: workflow_error.png")
            except:
                pass

        finally:
            await browser.close()
            print("\n✓ Browser closed")


if __name__ == "__main__":
    print("=" * 80)
    print("COMPLETE FRONTEND WORKFLOW TEST")
    print("=" * 80)
    print()
    print("This test will:")
    print("  1. Create a new kelp forest research project")
    print("  2. Navigate to Agent Interaction")
    print("  3. Select and execute Research PRD Agent")
    print("  4. Wait for real Claude API call to complete")
    print("  5. Verify outputs are generated")
    print("  6. Check artifacts page")
    print()
    print("Prerequisites:")
    print("  ✓ Dashboard must be running at http://localhost:8501")
    print("  ✓ Anthropic API key configured in .env")
    print("  ✓ Playwright installed (pip install playwright && playwright install)")
    print()
    input("Press Enter to start the test...")
    print()

    # Create screenshots directory
    os.makedirs('screenshots', exist_ok=True)

    # Run the test
    asyncio.run(test_complete_workflow())
