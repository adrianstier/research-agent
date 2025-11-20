"""
Demo Script - Creates a project and runs through the workflow programmatically
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.project_state import ProjectState, ProjectStage
from agents.all_agents import get_agent


def create_demo_project():
    """Create a demonstration research project."""

    print("=" * 70)
    print("  RESEARCH WORKFLOW SYSTEM - DEMO")
    print("=" * 70)
    print()

    # Create project
    print("1. Creating new research project...")
    project = ProjectState("demo-project-001", "Climate Change Impact on Marine Ecosystems")

    # Set project brief
    project_brief = """# Research Project Brief

## 1. Project Title
Climate Change Impact on Marine Ecosystems

## 2. Umbrella Question
How does ocean warming affect coral reef resilience and associated marine communities?

## 3. Nested Questions & Hypotheses
- Q1: Does increasing temperature reduce coral growth rates?
  - H1a: Higher temperatures will decrease calcification rates
  - H1b: Thermal stress will increase bleaching susceptibility
- Q2: How do fish communities respond to coral degradation?
  - H2a: Species richness will decline with coral cover loss
  - H2b: Trophic structure will shift toward generalists

## 4. System & Concepts
- Focal system: Tropical coral reef ecosystems
- Key taxa / entities: Scleractinian corals, reef fish assemblages
- Scales (space, time): 10 reef sites over 5 years
- Core mechanisms of interest: Thermal stress, bleaching, community shifts

## 5. Data Overview
- Data source(s): Field surveys (2019-2024), temperature loggers
- Observational vs experimental: Observational time series
- Response variables: Coral cover, fish abundance, community composition
- Predictor variables: Temperature, depth, wave exposure
- Random effects / grouping: Site, Year, Survey date

## 6. Target Outlet & Constraints
- Target journals: Nature Climate Change, Global Change Biology
- Word limits: 5000-7000 words
- Figure/table limits: 6-8 main figures

## 7. Deliverables
- Main manuscript
- Supplementary information
- Core figures (F1–F6)
- Reproducible code repo

## 8. Known Risks & Confounders
- Missing data from COVID-19 lockdowns (2020-2021)
- Potential confounding with local disturbances (storms, pollution)
- Limited spatial replication (n=10 sites)
"""

    project.set_project_brief(project_brief)
    print("   ✓ Project brief created")

    # Save project
    os.makedirs("data/projects", exist_ok=True)
    project.save("data/projects")
    print("   ✓ Project saved to data/projects/")
    print()

    # Step 1: Orchestrator
    print("2. Running Orchestrator to plan workflow...")
    orchestrator = get_agent('orchestrator')

    current_state = {
        'current_stage': project.current_stage.value,
        'completed_agents': [],
        'progress': project.get_progress()
    }

    inputs = {
        'project_brief': project.project_brief,
        'current_state': current_state
    }

    context = {'project_brief': project.project_brief}
    orch_outputs = orchestrator.execute(inputs, context)

    print("\n" + "─" * 70)
    print("ORCHESTRATOR RECOMMENDATIONS:")
    print("─" * 70)
    print(orch_outputs['project_summary'])
    print("\nNEXT ACTIONS:")
    for i, action in enumerate(orch_outputs['next_actions'], 1):
        print(f"\n{i}. {action['task']}")
        print(f"   Agent: {action['agent']}")
        print(f"   Rationale: {action['rationale']}")
    print("─" * 70)
    print()

    # Step 2: Research PRD Agent
    print("3. Executing Research PRD Agent...")
    prd_agent = get_agent('research_prd')

    prd_inputs = {
        'project_brief': project.project_brief,
        'data_dictionary': 'coral_cover: percent cover by coral species\nfish_count: individual fish counts by species\ntemperature: daily mean water temperature (°C)'
    }

    prd_outputs = prd_agent.execute(prd_inputs, context)

    # Store artifacts
    for output_name, output_content in prd_outputs.items():
        project.add_artifact(
            output_name,
            f"{output_name}_v1",
            output_content,
            {'agent': 'research_prd'}
        )

    project.add_agent_output('research_prd', prd_outputs)
    print("   ✓ Research PRD generated")
    print(f"   ✓ Created {len(prd_outputs)} artifacts:")
    for name in prd_outputs.keys():
        print(f"      - {name}")
    print()

    # Step 3: Literature Agent
    print("4. Executing Deep Literature Agent...")
    lit_agent = get_agent('literature')

    lit_inputs = {
        'project_brief': project.project_brief,
        'research_prd': prd_outputs['research_prd'],
        'seed_papers': 'Hughes et al. (2017) Global warming and recurrent mass bleaching of corals. Nature.'
    }

    lit_outputs = lit_agent.execute(lit_inputs, context)

    for output_name, output_content in lit_outputs.items():
        project.add_artifact(
            output_name,
            f"{output_name}_v1",
            output_content,
            {'agent': 'literature'}
        )

    project.add_agent_output('literature', lit_outputs)
    print("   ✓ Literature synthesis generated")
    print(f"   ✓ Created {len(lit_outputs)} artifacts")
    print()

    # Step 4: Framework Agent
    print("5. Executing Conceptual Framework Agent...")
    framework_agent = get_agent('framework')

    framework_inputs = {
        'research_prd': prd_outputs['research_prd'],
        'literature_synthesis': lit_outputs['thematic_synthesis']
    }

    framework_outputs = framework_agent.execute(framework_inputs, context)

    for output_name, output_content in framework_outputs.items():
        project.add_artifact(
            output_name,
            f"{output_name}_v1",
            output_content,
            {'agent': 'framework'}
        )

    project.add_agent_output('framework', framework_outputs)
    print("   ✓ Conceptual framework generated")
    print(f"   ✓ Created {len(framework_outputs)} artifacts")
    print()

    # Update progress
    project.set_stage(ProjectStage.FRAMEWORK)
    project.save("data/projects")

    # Final summary
    print("=" * 70)
    print("  DEMO COMPLETE - PROJECT SUMMARY")
    print("=" * 70)

    progress = project.get_progress()
    print(f"\nProject: {project.project_title}")
    print(f"ID: {project.project_id}")
    print(f"Stage: {project.current_stage.value}")
    print(f"\nArtifacts created: {len(project.get_artifacts())}")
    print(f"Agents executed: {len(project.agent_outputs)}")

    print("\n✓ Completed Agents:")
    for agent_name in project.agent_outputs.keys():
        print(f"  - {agent_name}")

    print("\n📁 All project data saved to: data/projects/demo-project-001.json")
    print("\n🎯 Next steps:")
    print("  1. View the project in the dashboard at http://localhost:8501")
    print("  2. Click 'Artifacts' to see all generated documents")
    print("  3. Continue with Data QA, EDA, and Modeling agents")
    print("  4. Use the Orchestrator to plan next steps")
    print()
    print("=" * 70)

    return project


if __name__ == "__main__":
    project = create_demo_project()
