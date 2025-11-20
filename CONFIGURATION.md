# Configuration Guide

This guide covers how to configure and customize the Research Workflow System.

## LLM Integration

The system supports multiple LLM providers for generating research content.

### Supported Providers

1. **Anthropic Claude** (Recommended)
2. **OpenAI GPT-4**
3. **Mock Provider** (Testing/Development)

### Configuration Options

#### Option 1: Environment Variables (Recommended)

Create a `.env` file in the project root:

```bash
# For Anthropic Claude
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# OR for OpenAI
OPENAI_API_KEY=your_openai_api_key_here
```

The system will automatically detect and use the available API key.

#### Option 2: Programmatic Configuration

```python
from core.llm_interface import configure_llm

# Configure Anthropic
configure_llm("anthropic", api_key="your_key_here")

# OR Configure OpenAI
configure_llm("openai", api_key="your_key_here")

# OR use Mock (no API calls)
configure_llm("mock")
```

#### Option 3: Dashboard Configuration

The dashboard will automatically use the mock provider if no API keys are detected. To enable real LLM generation:

1. Set environment variables as shown above
2. Restart the dashboard
3. The system will automatically detect and use the configured LLM

### Testing LLM Configuration

```python
from core.llm_interface import get_llm

llm = get_llm()
response = llm.generate(
    system_prompt="You are a helpful assistant.",
    user_prompt="Say hello!",
    max_tokens=100
)
print(response)
```

### LLM Provider Comparison

| Feature | Anthropic | OpenAI | Mock |
|---------|-----------|--------|------|
| Model | Claude 3.5 Sonnet | GPT-4 | N/A |
| Cost | $$$ | $$$ | Free |
| Quality | Excellent | Excellent | Template |
| Speed | Fast | Fast | Instant |
| Setup | API Key | API Key | None |

## Agent Customization

### Modifying Agent Prompts

Edit the `get_system_prompt()` method in any agent:

```python
# In agents/research_prd_agent.py
def get_system_prompt(self) -> str:
    return """
    You are the Research PRD Agent.

    [Add your custom instructions here]

    Your job is to...
    """
```

### Adjusting Agent Parameters

Control LLM parameters in agent execution:

```python
# In agent execute() method
llm_response = self.call_llm(
    inputs,
    context,
    temperature=0.7,  # 0.0 = deterministic, 1.0 = creative
    max_tokens=8000   # Maximum response length
)
```

### Creating Custom Agents

1. Create a new file in `agents/`:

```python
# agents/my_custom_agent.py
from core.base_agent import BaseAgent
from typing import Dict, List, Any

class MyCustomAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="My Custom Agent",
            role="What this agent does",
            mission="Success criteria"
        )

    def get_system_prompt(self) -> str:
        return "Your system prompt here..."

    def get_inputs(self) -> List[str]:
        return ["input1", "input2"]

    def get_outputs(self) -> List[str]:
        return ["output1", "output2"]

    def execute(self, inputs: Dict[str, Any],
               context: Dict[str, Any]) -> Dict[str, Any]:
        # Your implementation
        llm_response = self.call_llm(inputs, context)

        outputs = {
            'output1': llm_response,
            'output2': 'Additional content'
        }

        self.log_execution(inputs, outputs, 'success')
        return outputs
```

2. Register in `agents/all_agents.py`:

```python
from agents.my_custom_agent import MyCustomAgent

AGENT_REGISTRY = {
    # ... existing agents ...
    'my_custom': MyCustomAgent,
}
```

3. Use in the dashboard - it will appear automatically!

## Dashboard Customization

### Changing Theme and Styling

Create `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#0066cc"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

### Customizing Project Templates

Add new templates to `templates/`:

```bash
templates/
├── example_project_brief.md
├── ecology_project_template.md  # Add your own
└── medical_research_template.md  # Add your own
```

### Modifying Dashboard Layout

Edit `dashboard/app.py`:

```python
# Change page configuration
st.set_page_config(
    page_title="My Research System",
    page_icon="🔬",
    layout="wide",  # or "centered"
    initial_sidebar_state="expanded"  # or "collapsed"
)
```

## Project State Configuration

### Custom Project Stages

Edit `core/project_state.py`:

```python
class ProjectStage(Enum):
    INITIALIZATION = "initialization"
    # ... existing stages ...
    MY_CUSTOM_STAGE = "my_custom_stage"  # Add your stage
```

### Custom Task Statuses

```python
class TaskStatus(Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    PAUSED = "paused"  # Add custom status
```

### Changing Storage Location

```python
# In dashboard/app.py or your code
project.save("/custom/path/to/projects")
```

## Workflow Customization

### Modifying Agent Sequence

Edit `agents/orchestrator_agent.py`:

```python
def _plan_next_actions(self, project_brief, current_state):
    # Customize the workflow logic
    # Add your own decision tree

    if custom_condition:
        actions.append({
            'agent': 'My Custom Agent',
            'task': 'Do custom task',
            # ...
        })
```

### Parallel Agent Execution

```python
# Execute multiple agents simultaneously
from concurrent.futures import ThreadPoolExecutor

def execute_agents_parallel(agent_list, inputs, context):
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = []
        for agent_type in agent_list:
            agent = get_agent(agent_type)
            future = executor.submit(agent.execute, inputs, context)
            futures.append(future)

        results = [f.result() for f in futures]
        return results
```

## Performance Optimization

### Caching LLM Responses

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def cached_llm_call(system_prompt, user_prompt):
    llm = get_llm()
    return llm.generate(system_prompt, user_prompt)
```

### Batch Processing

```python
# Process multiple items efficiently
from core.llm_interface import get_llm

llm = get_llm()
prompts = [
    {'system_prompt': sp1, 'user_prompt': up1},
    {'system_prompt': sp2, 'user_prompt': up2},
]

results = llm.batch_generate(prompts)
```

### Reducing API Costs

1. **Use Templates First**: Develop workflow with mock provider
2. **Lower Temperature**: Use 0.3-0.5 for more deterministic outputs
3. **Reduce Max Tokens**: Set appropriate limits per agent
4. **Cache Results**: Store and reuse common responses

```python
# Conservative settings
llm_response = self.call_llm(
    inputs,
    context,
    temperature=0.3,  # More deterministic
    max_tokens=2000   # Shorter responses
)
```

## Integration Options

### External Data Sources

```python
# Add data connectors to agents
class DataQAAgent(BaseAgent):
    def load_data_from_url(self, url):
        # Load data from external source
        pass

    def connect_to_database(self, connection_string):
        # Connect to database
        pass
```

### Export Formats

```python
# Add export functionality
def export_to_latex(project):
    """Export project to LaTeX format."""
    pass

def export_to_word(project):
    """Export project to Word format."""
    pass
```

### Collaboration Features

```python
# Add user tracking
class ProjectState:
    def __init__(self, project_id, project_title, owner=None):
        self.owner = owner
        self.collaborators = []

    def add_collaborator(self, user_id, permissions):
        self.collaborators.append({
            'user_id': user_id,
            'permissions': permissions
        })
```

## Advanced Configuration

### Custom LLM Models

```python
# Use specific models
class AnthropicProvider(LLMProvider):
    def __init__(self, api_key=None, model="claude-3-5-sonnet-20241022"):
        self.model = model
        # ... rest of implementation

    def generate(self, system_prompt, user_prompt, **kwargs):
        message = self.client.messages.create(
            model=self.model,  # Use custom model
            # ...
        )
```

### Multi-Language Support

```python
# Add language parameter to agents
class BaseAgent(ABC):
    def __init__(self, name, role, mission, language="en"):
        self.language = language
        # ... rest of implementation

    def get_system_prompt(self):
        prompts = {
            "en": "English prompt...",
            "es": "Spanish prompt...",
            "fr": "French prompt..."
        }
        return prompts.get(self.language, prompts["en"])
```

### Logging and Monitoring

```python
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('research_workflow.log'),
        logging.StreamHandler()
    ]
)

# Use in agents
logger = logging.getLogger(__name__)
logger.info(f"Executing {self.name} with inputs: {list(inputs.keys())}")
```

## Environment-Specific Configuration

### Development

```bash
# .env.development
ANTHROPIC_API_KEY=test_key
DEBUG=True
LOG_LEVEL=DEBUG
```

### Production

```bash
# .env.production
ANTHROPIC_API_KEY=prod_key
DEBUG=False
LOG_LEVEL=INFO
CACHE_ENABLED=True
```

### Load Configuration

```python
import os
from dotenv import load_dotenv

# Load environment-specific config
env = os.getenv('ENVIRONMENT', 'development')
load_dotenv(f'.env.{env}')
```

## Troubleshooting

### LLM Not Working

1. Check API key is set: `echo $ANTHROPIC_API_KEY`
2. Verify package installed: `pip show anthropic`
3. Test connection:
   ```python
   from core.llm_interface import get_llm
   llm = get_llm()
   print(llm.provider_name)  # Should not be "mock"
   ```

### Dashboard Errors

1. Clear Streamlit cache: `Ctrl/Cmd + C` (in terminal) then restart
2. Check `data/projects/` directory exists and is writable
3. View error details in terminal where dashboard is running

### Agent Execution Failures

1. Check all required inputs are provided
2. Verify project brief is complete
3. Review error messages in dashboard or terminal
4. Check agent execution history: `agent.execution_history`

## Best Practices

1. **Start Simple**: Use mock provider for development
2. **Test Thoroughly**: Run test suite before production use
3. **Version Control**: Track agent prompt changes
4. **Document Changes**: Keep notes on customizations
5. **Monitor Costs**: Track API usage if using paid LLMs
6. **Backup Projects**: Regularly backup `data/projects/`
7. **Iterate Prompts**: Refine prompts based on output quality
8. **Use Templates**: Start with templates, enhance with LLM

## Resources

- Anthropic API Docs: https://docs.anthropic.com/
- OpenAI API Docs: https://platform.openai.com/docs
- Streamlit Docs: https://docs.streamlit.io/
- Project Repository: [Your repo URL]

---

For more help, see:
- [README.md](./README.md) - Full documentation
- [QUICKSTART.md](./QUICKSTART.md) - Quick start guide
- [templates/](./templates/) - Example projects
