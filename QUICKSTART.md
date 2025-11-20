# Quick Start Guide

Get your research project up and running in 15 minutes!

## Installation (5 minutes)

### Step 1: Install Python Dependencies

```bash
# Navigate to the project directory
cd research-agent

# Install required packages
pip install -r requirements.txt
```

### Step 2: Verify Installation

```bash
# Test that Streamlit is installed
streamlit --version

# Should output: Streamlit, version 1.28.0 or higher
```

## Launch Dashboard (1 minute)

```bash
streamlit run dashboard/app.py
```

Your browser will automatically open to `http://localhost:8501`

## Create Your First Project (5 minutes)

### Step 1: Create New Project

1. Click **"➕ New Project"** in the sidebar
2. Fill in the form:
   - **Project Title:** "My First Research Project"
   - **Project ID:** "first-project"
   - **Umbrella Research Question:** "What factors influence X in system Y?"
   - **Focal System:** "Your study system"
   - **Key Taxa/Entities:** "Main organisms or entities"
   - **Data Source(s):** "Brief description of your data"
   - **Target Journals:** "Target journal names"
3. Click **"Create Project"**

### Step 2: Use the Orchestrator

1. Click **"Orchestrator"** in the sidebar
2. Click **"Plan Next Steps"**
3. Review the recommended actions
4. Click **"Go to Research PRD Agent"** to start

### Step 3: Execute Your First Agent

1. The Research PRD Agent page will open
2. Review the agent's role and mission
3. The project brief is automatically loaded
4. Add a data dictionary (or leave as placeholder)
5. Click **"Execute Research PRD Agent"**
6. Review the generated outputs

### Step 4: View Your Artifacts

1. Click **"Artifacts"** in the sidebar
2. Browse generated documents
3. Expand to view content
4. Download any artifact using the "Download" button

## Using an Example Project (2 minutes)

Want to see the system in action? Use the example project:

### Step 1: Load Example Brief

1. Open `templates/example_project_brief.md`
2. Copy the entire content
3. Create a new project in the dashboard
4. Paste the example brief sections into the form

### Step 2: Run Through Workflow

1. **Orchestrator** → Get recommendations
2. **Research PRD Agent** → Generate structured problem definition
3. **Literature Agent** → Create literature synthesis
4. Continue through the workflow stages

## Typical Workflow

```
Create Project
    ↓
Use Orchestrator (Plan workflow)
    ↓
Research PRD Agent (Define problem)
    ↓
Literature Agent (Synthesize background)
    ↓
Conceptual Framework Agent (Create diagrams)
    ↓
Data QA Agent (Validate data)
    ↓
EDA Agent (Explore data)
    ↓
Modeling Agent (Plan analyses)
    ↓
Figure Factory Agent (Design figures)
    ↓
Writer Agent (Draft sections)
    ↓
Reviewer Agent (Internal review)
    ↓
Submission Agent (Prepare materials)
```

## Key Features to Try

### 1. Orchestrator Intelligence
- Analyzes your project state
- Recommends next steps
- Tracks completion

### 2. Agent Specialization
- Each agent has a specific role
- Reads detailed system prompts
- Generates structured outputs

### 3. Artifact Management
- All outputs are automatically saved
- Organized by type
- Downloadable in markdown format

### 4. Multi-Project Support
- Work on multiple projects
- Switch between projects easily
- Projects persist between sessions

## Tips for Success

### Start Simple
- Begin with a clear research question
- Fill in project brief as completely as possible
- Follow the orchestrator's recommendations

### Review Outputs
- Always review agent outputs before proceeding
- Refine and iterate as needed
- Add your own expertise to template outputs

### Sequential Workflow
- Complete stages in order
- Each stage builds on previous work
- Don't skip ahead without required inputs

### Save Your Work
- Projects auto-save to `data/projects/`
- Download important artifacts
- Back up project files regularly

## Common Tasks

### Switch Between Projects

```
Sidebar → Select Project dropdown → Choose project
```

### Re-run an Agent

```
Agent Interaction → Select Agent → Execute
```

### Export Artifacts

```
Artifacts → Expand artifact → Click "Download"
```

### Check Progress

```
Overview → View progress bar and task checklist
```

## Troubleshooting

### Dashboard Won't Start

**Problem:** Error when running `streamlit run dashboard/app.py`

**Solutions:**
1. Verify Python version: `python --version` (need 3.8+)
2. Reinstall dependencies: `pip install -r requirements.txt`
3. Try: `python -m streamlit run dashboard/app.py`

### Agent Execution Fails

**Problem:** Error when executing an agent

**Solutions:**
1. Check that all required inputs are provided
2. Verify project brief is complete
3. Look for specific error message in dashboard
4. Restart dashboard and try again

### Outputs Look Incomplete

**Current Implementation:** The system provides templates that need LLM integration

**To Enhance:**
1. See README.md section "Integrating LLM APIs"
2. Add Anthropic or OpenAI API keys
3. Modify agent `execute()` methods to call LLMs

### Projects Not Persisting

**Problem:** Projects disappear after closing dashboard

**Solutions:**
1. Check that `data/projects/` directory exists
2. Verify write permissions
3. Manually save: Projects auto-save on agent execution

## Next Steps

### 1. Complete a Full Project
Work through all stages with your research project to understand the full workflow.

### 2. Customize Agents
- Modify system prompts in `agents/all_agents.py`
- Add domain-specific guidance
- Adjust output formats

### 3. Integrate LLM APIs
- Add your API keys
- Connect to Claude, GPT-4, or other LLMs
- Get AI-generated outputs instead of templates

### 4. Extend the System
- Create custom agents for your needs
- Add new workflow stages
- Build domain-specific tools

## Getting Help

### Documentation
- Full README: [README.md](./README.md)
- Template documentation: [ai_research_workflow_agent_template.md](./ai_research_workflow_agent_template.md)
- Example project: [templates/example_project_brief.md](./templates/example_project_brief.md)

### Code Examples
- Agent implementations: `agents/all_agents.py`
- Base agent class: `core/base_agent.py`
- Project state management: `core/project_state.py`

### Best Practices
1. Always start with a complete project brief
2. Use the orchestrator to guide workflow
3. Review and refine agent outputs
4. Save artifacts externally for important work
5. Keep projects organized with clear naming

## Quick Reference

### Dashboard Navigation
- **Overview:** Project status and progress
- **Orchestrator:** Workflow planning
- **Agent Interaction:** Execute individual agents
- **Artifacts:** View and download outputs

### Agent Quick Access
Use sidebar buttons to jump directly to frequently used agents.

### Keyboard Shortcuts
- `Ctrl/Cmd + R`: Refresh dashboard
- `Ctrl/Cmd + K`: Clear cache (if needed)

## Example Session (Step-by-Step)

```
1. Start Dashboard
   $ streamlit run dashboard/app.py

2. Create Project
   - Click "New Project"
   - Enter: "Coral Restoration Study"
   - ID: "coral-2024"
   - Fill in research question and details
   - Click "Create Project"

3. Plan Workflow
   - Click "Orchestrator"
   - Click "Plan Next Steps"
   - Review recommendations
   - Note: "Start with Research PRD Agent"

4. Execute PRD Agent
   - Click "Go to Research PRD Agent"
   - Project brief auto-loads
   - Add data dictionary if available
   - Click "Execute Research PRD Agent"
   - Review 4 output artifacts generated

5. Continue Workflow
   - Return to Orchestrator
   - Get next recommendation
   - Execute Literature Agent
   - Continue through stages

6. Review Work
   - Click "Artifacts"
   - Browse all generated documents
   - Download key artifacts
   - Share with collaborators
```

## Success Checklist

After completing this guide, you should be able to:

- ✅ Launch the dashboard
- ✅ Create a new project
- ✅ Use the orchestrator to plan workflow
- ✅ Execute individual agents
- ✅ View and download artifacts
- ✅ Navigate between projects
- ✅ Understand the workflow stages

## Ready to Start?

```bash
# Launch the dashboard
streamlit run dashboard/app.py

# Start your research journey!
```

---

**Need More Help?** Check the full [README.md](./README.md) for detailed documentation.

**Want to See an Example?** Load the example project brief from [templates/example_project_brief.md](./templates/example_project_brief.md).

**Ready to Customize?** Explore the code in `agents/` and `core/` directories.
