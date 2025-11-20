# Development Workflow Agents for Research Agent

These AI agents are designed to help build and improve the Research Agent dashboard and codebase. They complement the research workflow agents by providing structured guidance for software development tasks.

## How These Agents Relate to Research Agent

The **research agents** (`agents/`) handle the research workflow:
- Research PRD → Literature Review → EDA → Modeling → Writing

The **development agents** (`dev-agents/`) help build the software that runs that workflow:
- Problem Framing → Architecture → Engineering → Testing → Deployment

## Agent Overview

| Agent | Use For |
|-------|---------|
| **0 - Orchestrator** | Planning multi-step development tasks |
| **1 - Problem Framer** | Defining new features or bug fixes |
| **3 - Product Manager** | Writing user stories for dashboard features |
| **4 - UX Designer** | Designing dashboard UI/UX improvements |
| **5 - System Architect** | Designing new components or refactoring |
| **6 - Engineer** | Implementing Python/Streamlit code |
| **7 - QA Test Engineer** | Writing Playwright tests, visual regression |
| **8 - DevOps** | Deployment, CI/CD setup |

## When to Use Each Agent

### Dashboard Improvements

**Adding a new dashboard feature:**
1. Use **Agent 3 (PM)** to write user stories
2. Use **Agent 4 (UX)** to design the UI
3. Use **Agent 6 (Engineer)** to implement in Streamlit
4. Use **Agent 7 (QA)** to write Playwright tests

**Fixing UI bugs:**
1. Use **Agent 7 (QA)** to analyze the issue with screenshots
2. Use **Agent 6 (Engineer)** to implement the fix
3. Re-run Playwright tests to verify

### Research Agent Improvements

**Adding a new research agent:**
1. Use **Agent 1 (Problem Framer)** to define the agent's purpose
2. Use **Agent 5 (Architect)** to design the agent class structure
3. Use **Agent 6 (Engineer)** to implement in Python

**Improving agent prompts:**
1. Use **Agent 1 (Problem Framer)** to clarify what the prompt should achieve
2. Use **Agent 6 (Engineer)** to iterate on the prompt text

### Testing & Quality

**Writing Playwright tests:**
1. Use **Agent 7 (QA)** for test strategy and code
2. Follow the visual regression patterns in the agent for screenshot testing

**Debugging test failures:**
1. Capture screenshots with Playwright
2. Use **Agent 7 (QA)** with Claude vision to analyze

## Visual Testing for Dashboard

The development agents include extensive Playwright visual testing capabilities. Here's how to use them with the Research Agent dashboard:

### Setup Visual Testing

```bash
# Install Playwright
pip install playwright
playwright install chromium

# Run the dashboard
./start_dashboard.sh
```

### Capture Dashboard Screenshots

```python
# test_visual_dashboard.py
from playwright.sync_api import sync_playwright

def capture_dashboard():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Capture main pages
        pages = [
            ('/', 'home'),
            ('/projects', 'projects'),
            ('/workflow', 'workflow'),
        ]

        for url, name in pages:
            page.goto(f'http://localhost:8501{url}')
            page.wait_for_load_state('networkidle')
            page.screenshot(path=f'screenshots/{name}.png', full_page=True)

        browser.close()

if __name__ == '__main__':
    capture_dashboard()
```

### AI-Powered Visual Review

After capturing screenshots, use Claude to analyze them:

```
Review this screenshot of the Research Agent dashboard and identify:

1. **UI Issues:**
   - Layout problems
   - Component alignment
   - Spacing inconsistencies

2. **UX Concerns:**
   - Confusing navigation
   - Missing feedback
   - Unclear CTAs

3. **Accessibility:**
   - Contrast issues
   - Touch target sizes
   - Missing labels

4. **Streamlit-Specific:**
   - Widget placement
   - State management hints
   - Performance indicators

Provide specific fixes for each issue.
```

## Development Workflow for This Project

### Example: Adding a New Feature to Dashboard

**Task:** Add a progress indicator for long-running agent tasks

1. **Problem Framing (Agent 1):**
   ```
   Use Agent 1 to define:
   - What feedback do users need during agent execution?
   - What states should be shown (pending, running, complete, error)?
   - What information should be displayed?
   ```

2. **UX Design (Agent 4):**
   ```
   Use Agent 4 to design:
   - Visual progress indicator (spinner, progress bar, steps)
   - Placement in the UI
   - States and transitions
   ```

3. **Architecture (Agent 5):**
   ```
   Use Agent 5 to design:
   - How to track agent progress in project_state.py
   - WebSocket or polling for updates
   - State management in Streamlit
   ```

4. **Implementation (Agent 6):**
   ```
   Use Agent 6 to implement:
   - Progress tracking in base_agent.py
   - Streamlit progress components
   - Real-time updates
   ```

5. **Testing (Agent 7):**
   ```
   Use Agent 7 to write:
   - Unit tests for progress tracking
   - Playwright E2E tests for UI
   - Visual regression tests for progress states
   ```

### Example: Fixing the Workflow Issues

Based on `FRONTEND_WORKFLOW_ISSUES_FOUND.md`, use the agents to fix each issue:

1. **Analyze Issues (Agent 7):**
   - Review the documented issues
   - Prioritize by severity
   - Identify root causes

2. **Plan Fixes (Agent 6):**
   - For each issue, plan the fix
   - Identify affected files
   - Note testing requirements

3. **Implement (Agent 6):**
   - Make code changes
   - Follow the patterns in the codebase

4. **Test (Agent 7):**
   - Run existing Playwright tests
   - Add new tests for fixed issues
   - Visual regression to ensure no UI breaks

## Key Files to Reference

When working with development agents on this project:

- `dashboard/app.py` - Main Streamlit dashboard
- `core/base_agent.py` - Base agent class for all research agents
- `core/project_state.py` - Project state management
- `agents/all_agents.py` - All research agent implementations
- `test_full_workflow_playwright.py` - Existing Playwright tests

## Agent Prompts Adapted for Research Agent

When using the development agents, adapt the prompts for this context:

**Instead of:**
```
You are Agent 6 working on a SaaS product...
```

**Use:**
```
You are Agent 6 working on the Research Agent system - a multi-agent research workflow tool built with Python and Streamlit. The system has 12 research agents and a web dashboard for managing research projects.

Key technologies:
- Python 3.9+
- Streamlit for dashboard
- Anthropic Claude API for agents
- Playwright for testing

Current task: [your task]
```

## Quick Reference

### Run Dashboard
```bash
./start_dashboard.sh
# or
streamlit run dashboard/app.py
```

### Run Tests
```bash
# Run Playwright tests
python test_full_workflow_playwright.py

# Run agent tests
python test_agents.py
```

### Capture Screenshots for Review
```bash
python test_dashboard_playwright.py
```

### Check Workflow Status
```bash
cat FRONTEND_WORKFLOW_ISSUES_FOUND.md
```

---

## Getting Help

- For research workflow questions → See `agents/` and `ai_research_workflow_agent_template.md`
- For development questions → Use the agents in this `dev-agents/` folder
- For dashboard issues → Check `FRONTEND_WORKFLOW_ISSUES_FOUND.md`
- For architecture → See `SYSTEM_ARCHITECTURE.md`
