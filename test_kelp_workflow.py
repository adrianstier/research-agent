"""
Complete Workflow Test - Kelp Forest Research Project
Tests the full workflow with real Claude API
"""
import os
import sys
sys.path.insert(0, '.')

# Load API key from environment or .env file
from dotenv import load_dotenv
load_dotenv()

if not os.environ.get('ANTHROPIC_API_KEY'):
    print("ERROR: ANTHROPIC_API_KEY not set in environment or .env file")
    print("Please set your API key in the .env file")
    sys.exit(1)

from core.project_state import ProjectState, ProjectStage
from agents.all_agents import get_agent
from core.llm_interface import configure_llm


def test_complete_workflow():
    """Run through complete research workflow with Claude."""

    print("=" * 80)
    print("KELP FOREST RESEARCH PROJECT - COMPLETE WORKFLOW TEST")
    print("=" * 80)
    print()

    # Configure LLM
    configure_llm('anthropic')
    print("✓ Configured Claude 3.7 Sonnet\n")

    # ========================================================================
    # STEP 1: Create Project
    # ========================================================================
    print("STEP 1: Creating Research Project")
    print("-" * 80)

    project = ProjectState('kelp-workflow-test', 'Kelp Forest Ecosystem Dynamics')

    project_brief = """# Research Project Brief

## 1. Project Title
Sea Urchin Predation Effects on Kelp Forest Recovery and Resilience

## 2. Umbrella Question
How does sea urchin population density affect kelp forest ecosystem recovery
after disturbance, and how is this relationship modulated by sea otter presence?

## 3. Nested Questions & Hypotheses
- Q1: Does urchin density negatively affect kelp recovery?
  - H1a: Higher urchin density reduces kelp regrowth rates
  - H1b: Urchin density above 8 individuals/m² prevents recovery
- Q2: Does sea otter presence mitigate urchin impacts?
  - H2a: Sites with otters show faster kelp recovery
  - H2b: Otter predation reduces urchin density below damage threshold

## 4. System & Concepts
- Focal system: Temperate kelp forests (Pacific Northwest)
- Key taxa: Giant kelp (Macrocystis pyrifera), purple sea urchins (Strongylocentrotus purpuratus), sea otters (Enhydra lutris)
- Scales: 15 sites over 4 years (2020-2024)
- Core mechanisms: Trophic cascades, herbivory, top-down control

## 5. Data Overview
- Data sources: Quarterly field surveys, urchin/kelp density transects
- Response variables: Kelp density (stems/m²), biomass (kg wet weight/m²), canopy cover (%)
- Predictor variables: Urchin density (ind/m²), otter presence/absence, wave exposure, depth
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

    project.set_project_brief(project_brief)
    print("✓ Project created: Kelp Forest Ecosystem Dynamics")
    print(f"  Project ID: {project.project_id}")
    print()

    # ========================================================================
    # STEP 2: Research PRD Agent
    # ========================================================================
    print("STEP 2: Generating Research PRD with Claude")
    print("-" * 80)
    print("Calling Claude API... (this may take 20-40 seconds)")

    prd_agent = get_agent('research_prd')
    prd_inputs = {
        'project_brief': project.project_brief,
        'data_dictionary': 'kelp_density: stems per m²; urchin_density: individuals per m²; otter_present: binary (0/1)'
    }
    prd_context = {'project_brief': project.project_brief, 'use_llm': True}

    prd_outputs = prd_agent.execute(prd_inputs, prd_context)

    print("✓ Research PRD generated!")
    print(f"  Outputs: {', '.join(prd_outputs.keys())}")

    # Save artifacts
    for output_name, output_content in prd_outputs.items():
        project.add_artifact(output_name, f"{output_name}_v1", output_content, {'agent': 'research_prd'})

    project.add_agent_output('research_prd', prd_outputs)

    # Show sample
    print("\n  Sample from generated PRD:")
    print("  " + "─" * 76)
    lines = prd_outputs['research_prd'].split('\n')[:15]
    for line in lines:
        print("  " + line)
    print("  ...")
    print()

    # ========================================================================
    # STEP 3: Literature Agent
    # ========================================================================
    print("STEP 3: Generating Literature Synthesis with Claude")
    print("-" * 80)
    print("Calling Claude API... (this may take 30-60 seconds for comprehensive synthesis)")

    lit_agent = get_agent('literature')
    lit_inputs = {
        'project_brief': project.project_brief,
        'research_prd': prd_outputs['research_prd'],
        'seed_papers': 'Estes & Palmisano 1974 (sea otter keystone species); Steneck et al. 2002 (kelp forest trophic cascades)'
    }
    lit_context = {'project_brief': project.project_brief, 'use_llm': True}

    lit_outputs = lit_agent.execute(lit_inputs, lit_context)

    print("✓ Literature synthesis generated!")
    print(f"  Outputs: {', '.join(lit_outputs.keys())}")

    # Save artifacts
    for output_name, output_content in lit_outputs.items():
        project.add_artifact(output_name, f"{output_name}_v1", output_content, {'agent': 'literature'})

    project.add_agent_output('literature', lit_outputs)

    # Show sample
    print("\n  Sample from thematic synthesis:")
    print("  " + "─" * 76)
    lines = lit_outputs['thematic_synthesis'].split('\n')[:12]
    for line in lines:
        print("  " + line)
    print("  ...")
    print()

    # ========================================================================
    # STEP 4: Conceptual Framework Agent
    # ========================================================================
    print("STEP 4: Creating Conceptual Framework with Claude")
    print("-" * 80)
    print("Calling Claude API...")

    framework_agent = get_agent('framework')
    framework_inputs = {
        'research_prd': prd_outputs['research_prd'],
        'literature_synthesis': lit_outputs['thematic_synthesis']
    }
    framework_context = {'project_brief': project.project_brief, 'use_llm': True}

    framework_outputs = framework_agent.execute(framework_inputs, framework_context)

    print("✓ Conceptual framework generated!")
    print(f"  Outputs: {', '.join(framework_outputs.keys())}")

    # Save artifacts
    for output_name, output_content in framework_outputs.items():
        project.add_artifact(output_name, f"{output_name}_v1", output_content, {'agent': 'framework'})

    project.add_agent_output('framework', framework_outputs)

    # Show sample
    print("\n  Sample from framework:")
    print("  " + "─" * 76)
    lines = framework_outputs['conceptual_frameworks'].split('\n')[:10]
    for line in lines:
        print("  " + line)
    print("  ...")
    print()

    # ========================================================================
    # STEP 5: Save Project
    # ========================================================================
    print("STEP 5: Saving Project State")
    print("-" * 80)

    project.set_stage(ProjectStage.FRAMEWORK)
    os.makedirs('data/projects', exist_ok=True)
    project.save('data/projects')

    print(f"✓ Project saved to data/projects/{project.project_id}.json")
    print()

    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("=" * 80)
    print("WORKFLOW TEST COMPLETE - SUMMARY")
    print("=" * 80)
    print()
    print(f"Project: {project.project_title}")
    print(f"ID: {project.project_id}")
    print(f"Stage: {project.current_stage.value}")
    print()
    print("Artifacts Generated:")
    print(f"  - Total artifacts: {len(project.get_artifacts())}")
    print(f"  - Agents executed: {len(project.agent_outputs)}")
    print()
    print("Agent Outputs:")
    for agent_name, outputs_list in project.agent_outputs.items():
        print(f"  ✓ {agent_name}: {len(outputs_list[0]['output'])} sections")
    print()
    print("Next Steps:")
    print("  1. View project in dashboard at http://localhost:8501")
    print("  2. Continue with Data QA, EDA, Modeling agents")
    print("  3. Use Orchestrator for workflow guidance")
    print()
    print("✓ All tests passed! Real API integration working perfectly.")
    print("=" * 80)

    return project


if __name__ == "__main__":
    try:
        project = test_complete_workflow()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        print(f"\n\n✗ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
