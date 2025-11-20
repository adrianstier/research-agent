"""
Test script for all agents
"""
from agents.all_agents import get_agent, list_agents
from core.project_state import ProjectState, ProjectStage


def test_agent_registry():
    """Test that all agents are registered."""
    print("Testing Agent Registry...")
    agents = list_agents()
    print(f"✓ Found {len(agents)} agents registered")

    for agent in agents:
        print(f"  - {agent['name']} ({agent['type']})")

    assert len(agents) == 12, "Expected 12 agents"
    print("✓ Agent registry test passed\n")


def test_agent_instantiation():
    """Test that all agents can be instantiated."""
    print("Testing Agent Instantiation...")
    agents = list_agents()

    for agent_info in agents:
        agent_type = agent_info['type']
        agent = get_agent(agent_type)

        assert agent.name == agent_info['name'], f"Name mismatch for {agent_type}"
        assert agent.role is not None, f"Role missing for {agent_type}"
        assert agent.mission is not None, f"Mission missing for {agent_type}"

        print(f"✓ {agent.name} instantiated successfully")

    print("✓ Agent instantiation test passed\n")


def test_agent_interfaces():
    """Test that all agents implement required interfaces."""
    print("Testing Agent Interfaces...")
    agents = list_agents()

    for agent_info in agents:
        agent = get_agent(agent_info['type'])

        # Test required methods
        assert hasattr(agent, 'get_system_prompt'), f"Missing get_system_prompt in {agent.name}"
        assert hasattr(agent, 'get_inputs'), f"Missing get_inputs in {agent.name}"
        assert hasattr(agent, 'get_outputs'), f"Missing get_outputs in {agent.name}"
        assert hasattr(agent, 'execute'), f"Missing execute in {agent.name}"

        # Test that methods return correct types
        system_prompt = agent.get_system_prompt()
        assert isinstance(system_prompt, str), f"System prompt must be string for {agent.name}"
        assert len(system_prompt) > 0, f"System prompt is empty for {agent.name}"

        inputs = agent.get_inputs()
        assert isinstance(inputs, list), f"Inputs must be list for {agent.name}"

        outputs = agent.get_outputs()
        assert isinstance(outputs, list), f"Outputs must be list for {agent.name}"

        print(f"✓ {agent.name} interface is correct")

    print("✓ Agent interface test passed\n")


def test_orchestrator():
    """Test orchestrator agent specifically."""
    print("Testing Orchestrator Agent...")

    orchestrator = get_agent('orchestrator')

    # Create test project
    project = ProjectState("test-project", "Test Project")
    project.set_project_brief("Test brief for research project")

    # Test orchestrator execution
    inputs = {
        'project_brief': project.project_brief,
        'current_state': {
            'current_stage': 'initialization',
            'completed_agents': [],
            'progress': {'completion_percentage': 0, 'tasks_completed': 0, 'tasks_total': 10}
        }
    }

    context = {'project_brief': project.project_brief}
    outputs = orchestrator.execute(inputs, context)

    # Verify outputs
    assert 'project_summary' in outputs, "Missing project_summary output"
    assert 'next_actions' in outputs, "Missing next_actions output"
    assert 'project_checklist' in outputs, "Missing project_checklist output"

    assert len(outputs['next_actions']) > 0, "No next actions recommended"
    assert outputs['next_actions'][0]['agent'] == 'Research PRD Agent', "First action should be Research PRD Agent"

    print(f"✓ Orchestrator recommended {len(outputs['next_actions'])} actions")
    print(f"✓ First action: {outputs['next_actions'][0]['task']}")
    print("✓ Orchestrator test passed\n")


def test_research_prd_agent():
    """Test Research PRD agent."""
    print("Testing Research PRD Agent...")

    agent = get_agent('research_prd')

    inputs = {
        'project_brief': "Test brief with research question about coral reefs",
        'data_dictionary': "Test data dictionary"
    }

    context = {'project_brief': inputs['project_brief']}
    outputs = agent.execute(inputs, context)

    # Verify outputs
    expected_outputs = agent.get_outputs()
    for output_name in expected_outputs:
        assert output_name in outputs, f"Missing expected output: {output_name}"

    print(f"✓ Generated {len(outputs)} outputs")
    print(f"✓ Outputs: {', '.join(outputs.keys())}")
    print("✓ Research PRD Agent test passed\n")


def test_project_state():
    """Test project state management."""
    print("Testing Project State Management...")

    # Create project
    project = ProjectState("test-proj-123", "Test Project")
    project.set_project_brief("This is a test research project")

    # Test adding artifacts
    project.add_artifact("research_prd", "prd_v1", "Test PRD content", {'agent': 'research_prd'})
    assert len(project.get_artifacts("research_prd")) == 1, "Artifact not added"

    # Test adding tasks
    project.add_task("Create PRD", "research_prd", "Generate research PRD", [])
    assert len(project.tasks) == 1, "Task not added"

    # Test progress calculation
    progress = project.get_progress()
    assert progress['tasks_total'] == 1, "Task count incorrect"
    assert progress['completion_percentage'] == 0, "Progress should be 0%"

    # Test adding agent outputs
    project.add_agent_output("research_prd", {"output": "test"})
    assert len(project.get_agent_outputs("research_prd")) == 1, "Agent output not stored"

    # Test serialization
    project_dict = project.to_dict()
    assert 'project_id' in project_dict, "Missing project_id in serialization"
    assert 'project_title' in project_dict, "Missing project_title in serialization"

    print("✓ Project created successfully")
    print("✓ Artifacts management working")
    print("✓ Task management working")
    print("✓ Progress calculation working")
    print("✓ Serialization working")
    print("✓ Project state test passed\n")


def test_agent_execution_flow():
    """Test execution flow through multiple agents."""
    print("Testing Agent Execution Flow...")

    # Create project
    project = ProjectState("flow-test", "Flow Test Project")
    project.set_project_brief("""
    # Research Project Brief
    ## Umbrella Question
    How does climate change affect marine ecosystems?
    """)

    # Execute Research PRD Agent
    prd_agent = get_agent('research_prd')
    prd_inputs = {
        'project_brief': project.project_brief,
        'data_dictionary': 'Test dictionary'
    }
    prd_outputs = prd_agent.execute(prd_inputs, {'project_brief': project.project_brief})

    # Store outputs
    for output_name, output_content in prd_outputs.items():
        project.add_artifact(output_name, f"{output_name}_v1", output_content)

    print(f"✓ Research PRD Agent generated {len(prd_outputs)} artifacts")

    # Execute Literature Agent using PRD outputs
    lit_agent = get_agent('literature')
    lit_inputs = {
        'project_brief': project.project_brief,
        'research_prd': prd_outputs['research_prd'],
        'seed_papers': 'Test papers'
    }
    lit_outputs = lit_agent.execute(lit_inputs, {'project_brief': project.project_brief})

    print(f"✓ Literature Agent generated {len(lit_outputs)} artifacts")

    # Execute Framework Agent using previous outputs
    framework_agent = get_agent('framework')
    framework_inputs = {
        'research_prd': prd_outputs['research_prd'],
        'literature_synthesis': lit_outputs['thematic_synthesis']
    }
    framework_outputs = framework_agent.execute(framework_inputs, {'project_brief': project.project_brief})

    print(f"✓ Framework Agent generated {len(framework_outputs)} artifacts")
    print("✓ Agent execution flow test passed\n")


def run_all_tests():
    """Run all tests."""
    print("=" * 60)
    print("RESEARCH WORKFLOW SYSTEM - TEST SUITE")
    print("=" * 60)
    print()

    tests = [
        test_agent_registry,
        test_agent_instantiation,
        test_agent_interfaces,
        test_project_state,
        test_orchestrator,
        test_research_prd_agent,
        test_agent_execution_flow,
    ]

    passed = 0
    failed = 0

    for test_func in tests:
        try:
            test_func()
            passed += 1
        except Exception as e:
            print(f"✗ {test_func.__name__} FAILED: {str(e)}\n")
            failed += 1

    print("=" * 60)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("=" * 60)

    if failed == 0:
        print("\n✓ ALL TESTS PASSED! System is ready to use.")
        print("\nNext steps:")
        print("1. Run: streamlit run dashboard/app.py")
        print("2. Create your first project")
        print("3. Start with the Orchestrator")
    else:
        print(f"\n✗ {failed} test(s) failed. Please fix before proceeding.")

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
