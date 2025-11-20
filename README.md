# AI Research Workflow System

A comprehensive multi-agent system for managing academic research projects from initial question to manuscript submission. This system coordinates specialized AI agents that handle different stages of the research workflow.

## Overview

This system implements the research workflow described in [ai_research_workflow_agent_template.md](./ai_research_workflow_agent_template.md), providing:

- **12 Specialized Agents** - Each handling a specific phase of research
- **Interactive Dashboard** - Streamlit-based UI for managing projects
- **Project State Management** - Track progress and artifacts
- **Workflow Orchestration** - Automated planning and coordination

## System Architecture

```
research-agent/
├── agents/              # All specialized agents
│   ├── orchestrator_agent.py
│   ├── research_prd_agent.py
│   └── all_agents.py   # Complete agent implementations
├── core/               # Core system components
│   ├── base_agent.py   # Base agent class
│   └── project_state.py # Project state management
├── dashboard/          # Streamlit dashboard
│   └── app.py         # Main dashboard application
├── templates/         # Project templates
├── data/             # Project data storage
│   └── projects/     # Saved projects
└── outputs/          # Generated outputs

```

## Agents

### 1. Orchestrator Agent
Coordinates all specialized agents and plans the research workflow.

### 2. Research PRD Agent
Converts high-level research questions into precise, structured problem definitions with:
- Hypothesis trees
- Variable definitions
- Causal diagrams
- Risk analysis

### 3. Deep Literature Agent
Conducts structured literature exploration:
- Thematic synthesis
- Gap analysis
- Methods summary
- Introduction outline

### 4. Conceptual Framework Agent
Creates conceptual frameworks linking:
- Literature to hypotheses
- Mechanisms to predictions
- Theory to data

### 5. Data QA Agent
Designs data quality assessment plans:
- Structural validation
- Variable checks
- QA plots and diagnostics
- Cleaning procedures

### 6. EDA Agent
Systematic exploratory data analysis:
- Distribution characterization
- Relationship exploration
- Pattern identification
- Modeling recommendations

### 7. Modeling Agent
Statistical analysis planning:
- Model specifications
- Hypothesis-to-model mapping
- Diagnostics plans
- Sensitivity analyses

### 8. Figure Factory Agent
Designs publication-quality figures:
- Figure inventory
- Panel designs
- Caption drafts
- Code templates

### 9. Scientific Writer Agent
Writes manuscript sections:
- Introduction
- Methods
- Results
- Discussion

### 10. Reference Agent
Manages citations and references:
- Citation formatting
- Reference list generation
- Consistency checking

### 11. Reviewer Agent
Internal manuscript review:
- Multiple reviewer perspectives
- Major and minor comments
- Revision recommendations

### 12. Submission Agent
Prepares submission materials:
- Cover letters
- Highlights
- Author statements
- Compliance checklists

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone or download this repository:
```bash
cd research-agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Set up API keys for LLM integration:
```bash
# Create .env file
echo "ANTHROPIC_API_KEY=your_key_here" > .env
echo "OPENAI_API_KEY=your_key_here" >> .env
```

## Usage

### Starting the Dashboard

Launch the interactive dashboard:

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser at `http://localhost:8501`

### Creating a New Project

1. Click "New Project" in the sidebar
2. Fill in the project details:
   - Project title
   - Project ID (unique identifier)
   - Research question
   - Focal system and taxa
   - Data sources
   - Target journals
3. Click "Create Project"

### Working with Agents

#### Using the Orchestrator

1. Navigate to "Orchestrator" in the sidebar
2. Click "Plan Next Steps"
3. Review recommended actions
4. Click "Go to [Agent Name]" to execute recommended agents

#### Manual Agent Execution

1. Navigate to "Agent Interaction"
2. Select an agent from the dropdown
3. Review required inputs (automatically populated when available)
4. Provide any missing inputs
5. Click "Execute [Agent Name]"
6. Review generated outputs

### Project Workflow

The typical workflow follows these stages:

1. **Initialization** - Create project and define research brief
2. **Framing** - Use Research PRD Agent to structure the problem
3. **Literature** - Use Deep Literature Agent for synthesis
4. **Framework** - Use Conceptual Framework Agent for diagrams
5. **Data QA** - Use Data QA Agent to validate data
6. **EDA** - Use EDA Agent for exploration
7. **Modeling** - Use Modeling Agent for analysis planning
8. **Figures** - Use Figure Factory Agent for visualizations
9. **Writing** - Use Scientific Writer Agent for manuscript sections
10. **Review** - Use Reviewer Agent for internal review
11. **Submission** - Use Submission Agent for materials preparation

### Viewing Artifacts

1. Navigate to "Artifacts" in the sidebar
2. Browse generated artifacts by type
3. Expand any artifact to view content
4. Click "Download" to save artifacts

## Using Agents Programmatically

You can also use agents directly in Python:

```python
from agents.all_agents import get_agent
from core.project_state import ProjectState

# Create a project
project = ProjectState("my-project", "My Research Project")
project.set_project_brief("Your research brief here...")

# Get an agent
agent = get_agent('research_prd')

# Execute the agent
inputs = {
    'project_brief': project.project_brief,
    'data_dictionary': 'Your data dictionary...'
}
context = {'project_brief': project.project_brief}
outputs = agent.execute(inputs, context)

# Use outputs
print(outputs['research_prd'])
```

## Project State Management

Projects are automatically saved to `data/projects/` as JSON files. You can:

- Load existing projects from the dashboard
- Export project state for backup
- Share project files with collaborators
- Version control project files

## Extending the System

### Adding Custom Agents

1. Create a new agent class inheriting from `BaseAgent`:

```python
from core.base_agent import BaseAgent

class MyCustomAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="My Custom Agent",
            role="What this agent does",
            mission="Success criteria for this agent"
        )

    def get_system_prompt(self) -> str:
        return "Your LLM system prompt here..."

    def get_inputs(self) -> List[str]:
        return ["input1", "input2"]

    def get_outputs(self) -> List[str]:
        return ["output1", "output2"]

    def execute(self, inputs, context):
        # Your implementation
        return outputs
```

2. Register in `agents/all_agents.py`:

```python
AGENT_REGISTRY['my_custom'] = MyCustomAgent
```

### Integrating LLM APIs

The current implementation provides templates. To integrate actual LLM calls:

1. Install your preferred LLM library (Anthropic, OpenAI, etc.)
2. Modify the `execute()` method in each agent to call the LLM
3. Use the `format_prompt()` method to prepare prompts
4. Parse and structure LLM responses into the expected output format

Example:

```python
def execute(self, inputs, context):
    # Format prompt for LLM
    prompt = self.format_prompt(inputs, context)

    # Call LLM (example with Anthropic)
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=4096,
        system=self.get_system_prompt(),
        messages=[{"role": "user", "content": prompt}]
    )

    # Parse response
    response_text = message.content[0].text

    # Structure outputs
    outputs = self._parse_response(response_text)

    return outputs
```

## Features

### Dashboard Features

- **Project Overview** - Real-time progress tracking
- **Task Management** - Automated task generation and tracking
- **Agent Coordination** - Intelligent workflow planning
- **Artifact Management** - Centralized storage and retrieval
- **Multi-Project Support** - Work on multiple projects simultaneously

### Agent Features

- **Structured Prompts** - Carefully designed system prompts for each role
- **Input Validation** - Ensures all required inputs are provided
- **Execution Logging** - Track agent executions and history
- **Output Formatting** - Consistent, structured output formats
- **Context Awareness** - Agents can access previous outputs

## Best Practices

1. **Start with the Orchestrator** - Let it guide your workflow
2. **Complete Stages Sequentially** - Each stage builds on previous work
3. **Review Agent Outputs** - Verify and refine before proceeding
4. **Save Regularly** - Projects auto-save, but download important artifacts
5. **Use Descriptive Names** - Name projects and artifacts clearly
6. **Document Decisions** - Add notes to artifacts about key choices

## Troubleshooting

### Dashboard won't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

### Agents not executing
- Check that required inputs are provided
- Verify project brief is complete
- Review error messages in the dashboard

### Outputs not saving
- Ensure `data/projects/` directory exists and is writable
- Check disk space
- Verify project ID is valid (no special characters)

## Contributing

This system is designed to be extended. Consider contributing:

- New specialized agents
- Enhanced LLM integration
- Additional visualization tools
- Improved workflow logic
- Documentation improvements

## License

This project is provided as a research tool template. Modify and extend as needed for your research workflow.

## Citation

If you use this system in your research, please cite:

```
AI Research Workflow System (2024)
A multi-agent system for academic research workflow management
```

## Support

For issues, questions, or suggestions:
- Review the template document: [ai_research_workflow_agent_template.md](./ai_research_workflow_agent_template.md)
- Check existing project examples in `templates/`
- Review agent documentation in `agents/`

## Acknowledgments

Based on the AI-Integrated Research Workflow template, designed to streamline academic research from question to publication.

---

**Version:** 1.0.0
**Last Updated:** 2024
**Status:** Production Ready
