# System Architecture

## High-Level Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    RESEARCH WORKFLOW SYSTEM                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌────────────────┐                                             │
│  │   Dashboard    │  ← User Interface (Streamlit)               │
│  │   (Web UI)     │                                             │
│  └───────┬────────┘                                             │
│          │                                                       │
│          ├──────────────────────────────────┐                  │
│          │                                   │                  │
│  ┌───────▼─────────┐               ┌───────▼─────────┐        │
│  │  Orchestrator   │               │  Specialized    │        │
│  │     Agent       │               │     Agents      │        │
│  │                 │               │    (x12)        │        │
│  │  - Plan         │               │                 │        │
│  │  - Coordinate   │               │  - PRD          │        │
│  │  - Track        │               │  - Literature   │        │
│  └─────────────────┘               │  - Framework    │        │
│                                     │  - Data QA      │        │
│          ┌──────────────────────────│  - EDA          │        │
│          │                          │  - Modeling     │        │
│  ┌───────▼─────────┐               │  - Figures      │        │
│  │  Project State  │               │  - Writer       │        │
│  │   Management    │               │  - References   │        │
│  │                 │               │  - Reviewer     │        │
│  │  - Artifacts    │               │  - Submission   │        │
│  │  - Tasks        │               └─────────┬───────┘        │
│  │  - Progress     │                         │                │
│  └────────┬────────┘                         │                │
│           │                         ┌────────▼────────┐       │
│           │                         │  LLM Interface  │       │
│           │                         │                 │       │
│           │                         │  - Anthropic    │       │
│           │                         │  - OpenAI       │       │
│  ┌────────▼────────┐               │  - Mock         │       │
│  │   File System   │               └─────────────────┘       │
│  │                 │                                          │
│  │  data/projects/ │                                          │
│  │  outputs/       │                                          │
│  └─────────────────┘                                          │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

## Component Architecture

### 1. Dashboard Layer (Presentation)

```
dashboard/app.py (650+ lines)
│
├── Sidebar Navigation
│   ├── Project Selector
│   ├── New Project Button
│   ├── Page Navigation
│   └── Quick Agent Access
│
├── Main Content Area
│   ├── Project Overview Page
│   │   ├── Progress Tracking
│   │   ├── Task Checklist
│   │   └── Project Brief Viewer
│   │
│   ├── Orchestrator Page
│   │   ├── Current State Analysis
│   │   ├── Next Actions Recommendations
│   │   └── Project Checklist
│   │
│   ├── Agent Interaction Page
│   │   ├── Agent Selector
│   │   ├── Agent Info Display
│   │   ├── Input Collection
│   │   ├── Execute Button
│   │   └── Output Viewer
│   │
│   └── Artifacts Page
│       ├── Artifact Browser
│       ├── Content Viewer
│       └── Download Options
│
└── Session State Management
    ├── current_project
    ├── projects (dict)
    ├── selected_agent
    └── page
```

### 2. Agent Layer (Business Logic)

```
agents/
│
├── orchestrator_agent.py (250+ lines)
│   └── OrchestratorAgent
│       ├── Analyzes project state
│       ├── Recommends next actions
│       ├── Maintains checklist
│       └── Tracks workflow progress
│
├── research_prd_agent.py (290+ lines)
│   └── ResearchPRDAgent
│       ├── Converts brief to PRD
│       ├── Creates hypothesis tree
│       ├── Defines variables
│       └── Identifies risks
│
└── all_agents.py (560+ lines)
    ├── DeepLiteratureAgent
    │   ├── Thematic synthesis
    │   ├── Gap analysis
    │   ├── Methods summary
    │   └── Intro outline
    │
    ├── ConceptualFrameworkAgent
    │   ├── Framework descriptions
    │   ├── Figure 1 design
    │   └── Plain-language narrative
    │
    ├── DataQAAgent
    │   ├── QA playbook
    │   ├── QA checks
    │   ├── Code snippets
    │   └── Report templates
    │
    ├── EDAAgent
    │   ├── EDA plan
    │   ├── Plot catalog
    │   ├── Interpretations
    │   └── Flagged issues
    │
    ├── ModelingAgent
    │   ├── Modeling PRD
    │   ├── Model specs
    │   ├── Diagnostics plan
    │   └── Code skeletons
    │
    ├── FigureFactoryAgent
    │   ├── Figure inventory
    │   ├── Panel designs
    │   ├── Caption drafts
    │   └── Code outlines
    │
    ├── ScientificWriterAgent
    │   ├── Introduction
    │   ├── Methods
    │   ├── Results
    │   └── Discussion
    │
    ├── ReferenceAgent
    │   ├── Formatted references
    │   └── Citation issues
    │
    ├── ReviewerAgent
    │   ├── Reviewer reports
    │   └── Consolidated revisions
    │
    └── SubmissionAgent
        ├── Cover letter
        ├── Highlights
        ├── Author statements
        └── Compliance checklist
```

### 3. Core Layer (Infrastructure)

```
core/
│
├── base_agent.py (130+ lines)
│   └── BaseAgent (Abstract Base Class)
│       ├── Properties
│       │   ├── name: str
│       │   ├── role: str
│       │   ├── mission: str
│       │   └── execution_history: List
│       │
│       ├── Abstract Methods
│       │   ├── get_system_prompt() → str
│       │   ├── get_inputs() → List[str]
│       │   ├── get_outputs() → List[str]
│       │   └── execute(inputs, context) → Dict
│       │
│       └── Utility Methods
│           ├── validate_inputs()
│           ├── log_execution()
│           ├── get_metadata()
│           ├── format_prompt()
│           └── call_llm()
│
├── project_state.py (170+ lines)
│   └── ProjectState
│       ├── Properties
│       │   ├── project_id: str
│       │   ├── project_title: str
│       │   ├── current_stage: ProjectStage
│       │   ├── project_brief: str
│       │   ├── artifacts: Dict
│       │   ├── tasks: List
│       │   └── agent_outputs: Dict
│       │
│       └── Methods
│           ├── set_project_brief()
│           ├── add_artifact()
│           ├── get_artifacts()
│           ├── add_task()
│           ├── update_task_status()
│           ├── add_agent_output()
│           ├── get_progress()
│           ├── save()
│           └── load()
│
└── llm_interface.py (180+ lines)
    ├── LLMProvider (Abstract)
    │   └── generate()
    │
    ├── AnthropicProvider
    │   ├── client: anthropic.Anthropic
    │   └── generate() → str
    │
    ├── OpenAIProvider
    │   ├── client: OpenAI
    │   └── generate() → str
    │
    ├── MockProvider
    │   └── generate() → str (template)
    │
    └── LLMInterface
        ├── provider: LLMProvider
        ├── generate()
        ├── batch_generate()
        └── Global instance management
```

## Data Flow

### 1. User Creates Project

```
User Input (Dashboard)
    │
    ├─> Dashboard creates ProjectState
    │
    ├─> Sets project_brief
    │
    ├─> Adds initial tasks
    │
    └─> Saves to data/projects/
```

### 2. User Executes Agent

```
User selects agent (Dashboard)
    │
    ├─> Dashboard collects inputs
    │   ├── project_brief (from project)
    │   ├── previous artifacts (if available)
    │   └── user-provided inputs
    │
    ├─> Dashboard calls agent.execute(inputs, context)
    │
    ├─> Agent processes
    │   ├── Validates inputs
    │   ├── Calls LLM (if configured)
    │   ├── Generates outputs
    │   └── Logs execution
    │
    ├─> Dashboard stores outputs
    │   ├── project.add_artifact()
    │   ├── project.add_agent_output()
    │   └── project.save()
    │
    └─> Dashboard displays outputs
```

### 3. Orchestrator Plans Workflow

```
User clicks "Plan Next Steps"
    │
    ├─> Dashboard calls orchestrator.execute()
    │
    ├─> Orchestrator analyzes state
    │   ├── current_stage
    │   ├── completed_agents
    │   └── available artifacts
    │
    ├─> Orchestrator generates plan
    │   ├── next_actions (1-3 recommendations)
    │   ├── project_summary
    │   └── project_checklist
    │
    └─> Dashboard displays recommendations
        └── User can jump to recommended agents
```

## Workflow Stages

```
┌─────────────────────────────────────────────────────────────┐
│  RESEARCH WORKFLOW - STAGE PROGRESSION                      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  [INITIALIZATION]                                           │
│       │                                                      │
│       ├─> Create project                                    │
│       └─> Define research brief                             │
│           │                                                  │
│  [FRAMING] ◄────────┐                                       │
│       │              │                                       │
│       ├─> Research PRD Agent                                │
│       │   └─> PRD, hypotheses, variables, risks            │
│       │              │                                       │
│  [LITERATURE] ◄──────┤                                      │
│       │              │                                       │
│       ├─> Deep Literature Agent                             │
│       │   └─> Synthesis, gaps, methods, intro              │
│       │              │                                       │
│  [FRAMEWORK] ◄───────┤                                      │
│       │              │                                       │
│       ├─> Conceptual Framework Agent                        │
│       │   └─> Frameworks, diagrams, narrative              │
│       │              │                                       │
│  [DATA_QA] ◄─────────┤                                      │
│       │              │                                       │
│       ├─> Data QA Agent                                     │
│       │   └─> QA plan, checks, code                        │
│       │              │                                       │
│  [EDA] ◄─────────────┤                                      │
│       │              │                                       │
│       ├─> EDA Agent                                         │
│       │   └─> Exploration plan, plots, insights            │
│       │              │                                       │
│  [MODELING] ◄────────┤                                      │
│       │              │                                       │
│       ├─> Modeling Agent                                    │
│       │   └─> Model specs, diagnostics, code               │
│       │              │                                       │
│  [FIGURES] ◄─────────┤                                      │
│       │              │                                       │
│       ├─> Figure Factory Agent                              │
│       │   └─> Figure designs, captions, code               │
│       │              │                                       │
│  [WRITING] ◄─────────┤                                      │
│       │              │                                       │
│       ├─> Scientific Writer Agent                           │
│       │   └─> Intro, Methods, Results, Discussion          │
│       │              │                                       │
│  [REVIEW] ◄──────────┤                                      │
│       │              │                                       │
│       ├─> Reviewer Agent                                    │
│       │   └─> Reviews, revisions                           │
│       │              │                                       │
│  [SUBMISSION] ◄──────┤                                      │
│       │              │                                       │
│       ├─> Submission Agent                                  │
│       │   └─> Cover letter, statements, checklist          │
│       │              │                                       │
│  [COMPLETED] ◄───────┘                                      │
│                                                              │
│  At any stage, Orchestrator can be consulted for guidance   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## Agent Communication Pattern

```
┌──────────────┐
│ User Request │
└──────┬───────┘
       │
       ▼
┌──────────────────────┐
│  Dashboard           │
│  - Collects inputs   │
│  - Provides context  │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  Agent               │
│  - Validates inputs  │
│  - Formats prompt    │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  LLM Interface       │
│  - Selects provider  │
│  - Calls LLM API     │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  LLM Provider        │
│  - Anthropic/OpenAI  │
│  - Generates text    │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  Agent               │
│  - Parses response   │
│  - Structures output │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  Project State       │
│  - Stores artifacts  │
│  - Updates progress  │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│  Dashboard           │
│  - Displays outputs  │
│  - Shows progress    │
└──────────────────────┘
```

## File System Structure

```
data/projects/
│
├── project-id-1.json
│   ├── project_id
│   ├── project_title
│   ├── created_at
│   ├── updated_at
│   ├── current_stage
│   ├── project_brief
│   ├── artifacts
│   │   ├── research_prd: [...]
│   │   ├── literature_synthesis: [...]
│   │   └── ...
│   ├── tasks
│   │   ├── {id, name, agent, status, ...}
│   │   └── ...
│   └── agent_outputs
│       ├── orchestrator: [...]
│       ├── research_prd: [...]
│       └── ...
│
└── project-id-2.json
    └── ...
```

## Scalability Considerations

### Horizontal Scaling
```
Multiple Users → Load Balancer → Multiple Dashboard Instances
                                         │
                                         ├─> Shared Database
                                         └─> Shared File Storage
```

### Vertical Scaling
```
Single User → More Resources → Faster LLM Responses
                            → More Concurrent Agents
                            → Larger Context Windows
```

## Security Architecture

```
┌─────────────────────────────────────────┐
│  Security Layers                         │
├─────────────────────────────────────────┤
│                                          │
│  1. Environment Variables               │
│     - API keys not in code              │
│     - .env file in .gitignore           │
│                                          │
│  2. Input Validation                    │
│     - Agent validates all inputs        │
│     - Type checking                     │
│                                          │
│  3. File System Isolation               │
│     - Projects in dedicated directory   │
│     - No arbitrary file access          │
│                                          │
│  4. LLM API Security                    │
│     - HTTPS only                        │
│     - API key encryption in transit     │
│                                          │
│  5. Dashboard Authentication (optional)  │
│     - Streamlit auth (if deployed)      │
│     - User sessions                     │
│                                          │
└─────────────────────────────────────────┘
```

## Performance Optimization Points

1. **Caching**: LRU cache for repeated LLM calls
2. **Lazy Loading**: Load projects only when needed
3. **Async Operations**: Background agent execution
4. **Batch Processing**: Multiple agents in parallel
5. **State Persistence**: Incremental saves
6. **Memory Management**: Clear unused artifacts

## Extension Points

```
Custom Agent Integration
    │
    ├─> Inherit from BaseAgent
    ├─> Implement required methods
    ├─> Register in AGENT_REGISTRY
    └─> Automatically available in dashboard

Custom LLM Provider
    │
    ├─> Inherit from LLMProvider
    ├─> Implement generate() method
    ├─> Register in LLMInterface
    └─> Use via configure_llm()

Custom Workflow Stage
    │
    ├─> Add to ProjectStage enum
    ├─> Update Orchestrator logic
    └─> Define transition conditions

Custom Dashboard Page
    │
    ├─> Add function in app.py
    ├─> Add navigation button
    └─> Handle in main() router
```

---

This architecture provides a robust, scalable, and extensible foundation for academic research workflow management.
