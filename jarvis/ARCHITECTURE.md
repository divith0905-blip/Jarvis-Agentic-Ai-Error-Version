# 🏗️ Agentic AI Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  Web UI      │  │  Voice Mode  │  │  Text Mode   │          │
│  │ (index.html) │  │  (voice.py)  │  │  (terminal)  │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
└─────────┼──────────────────┼──────────────────┼─────────────────┘
          │                  │                  │
          └──────────────────┴──────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      MAIN CONTROLLER                             │
│                       (jarvis.py)                                │
│  • Routes commands                                               │
│  • Manages conversation flow                                     │
│  • Coordinates components                                        │
└─────────────────────┬───────────────────────────────────────────┘
                      │
          ┌───────────┴───────────┐
          │                       │
          ▼                       ▼
┌──────────────────┐    ┌──────────────────────────────────────┐
│  SKILLS ROUTER   │    │      AGENTIC AI CORE                 │
│   (skills.py)    │    │     (agent_core.py)                  │
│                  │    │                                      │
│ • Time/Date      │    │  ┌────────────────────────────────┐ │
│ • Weather        │    │  │    DECISION ENGINE             │ │
│ • System Info    │    │  │  • Analyze query complexity    │ │
│ • Apps           │    │  │  • Determine if planning needed│ │
│ • Quick Commands │    │  └────────────┬───────────────────┘ │
└──────────────────┘    │               │                      │
                        │   ┌───────────┴──────────┐           │
                        │   │                      │           │
                        │   ▼                      ▼           │
                        │ ┌──────────┐      ┌──────────────┐  │
                        │ │  Simple  │      │   Complex    │  │
                        │ │  Query   │      │    Goal      │  │
                        │ └────┬─────┘      └──────┬───────┘  │
                        │      │                   │           │
                        │      ▼                   ▼           │
                        │ ┌─────────┐      ┌──────────────┐   │
                        │ │ brain.py│      │   PLANNER    │   │
                        │ │ (Gemini)│      │              │   │
                        │ └─────────┘      │ • Break down │   │
                        │                  │   goal       │   │
                        │                  │ • Identify   │   │
                        │                  │   tools      │   │
                        │                  │ • Create     │   │
                        │                  │   task graph │   │
                        │                  └──────┬───────┘   │
                        │                         │           │
                        │                         ▼           │
                        │                  ┌──────────────┐   │
                        │                  │   EXECUTOR   │   │
                        │                  │              │   │
                        │                  │ • Run tasks  │   │
                        │                  │ • Manage     │   │
                        │                  │   dependencies│  │
                        │                  │ • Collect    │   │
                        │                  │   results    │   │
                        │                  └──────┬───────┘   │
                        │                         │           │
                        │                         ▼           │
                        │                  ┌──────────────┐   │
                        │                  │ SYNTHESIZER  │   │
                        │                  │              │   │
                        │                  │ • Combine    │   │
                        │                  │   results    │   │
                        │                  │ • Generate   │   │
                        │                  │   final      │   │
                        │                  │   answer     │   │
                        │                  └──────────────┘   │
                        └──────────────────────────────────────┘
                                           │
                        ┌──────────────────┴──────────────────┐
                        │                                     │
                        ▼                                     ▼
            ┌────────────────────┐              ┌────────────────────┐
            │   TOOL REGISTRY    │              │   MEMORY SYSTEM    │
            │    (tools.py)      │              │                    │
            │                    │              │ • Short-term       │
            │ 20+ Tools:         │              │ • Long-term        │
            │                    │              │ • Knowledge base   │
            │ 🌐 Information     │              │ • Task history     │
            │  • web_search      │              └────────────────────┘
            │  • wikipedia       │
            │  • arxiv_search    │
            │  • news_search     │
            │  • github_search   │
            │  • youtube_search  │
            │  • weather         │
            │  • web_scrape      │
            │                    │
            │ 💻 Computation     │
            │  • calculate       │
            │  • python_exec     │
            │  • system_cmd      │
            │                    │
            │ 📁 Data            │
            │  • file_ops        │
            │  • api_request     │
            │  • database_query  │
            │                    │
            │ 🔬 Analysis        │
            │  • image_analysis  │
            │  • text_analysis   │
            │  • code_analysis   │
            │  • translation     │
            │                    │
            │ ✨ Generation      │
            │  • code_gen        │
            │  • visualize       │
            └────────────────────┘
```

## Data Flow

### Simple Query Flow
```
User Input
    ↓
Skills Router (checks for built-in commands)
    ↓
brain.py (Gemini AI)
    ↓
Response
```

### Complex Query Flow (Agentic)
```
User Input
    ↓
Agent Core (analyzes complexity)
    ↓
Planner (creates multi-step plan)
    ↓
┌─────────────────────────────────┐
│  Task 1: web_search             │
│  Task 2: arxiv_search           │
│  Task 3: wikipedia              │
│  Task 4: synthesize (reasoning) │
└─────────────────────────────────┘
    ↓
Executor (runs tasks in order)
    ↓
┌─────────────────────────────────┐
│  Result 1: [web data]           │
│  Result 2: [papers]             │
│  Result 3: [wiki info]          │
│  Result 4: [synthesis]          │
└─────────────────────────────────┘
    ↓
Synthesizer (combines all results)
    ↓
Comprehensive Answer
```

## Component Details

### 1. Agent Core (`agent_core.py`)

**Responsibilities**:
- Query complexity analysis
- Decision making (simple vs complex)
- Memory management
- Coordination of all components

**Key Classes**:
- `AgenticAI`: Main agent controller
- `AgentPlanner`: Creates and executes plans
- `AgentMemory`: Manages memory systems
- `ToolRegistry`: Registers and manages tools

### 2. Tool Registry (`tools.py`)

**Categories**:
1. **Information Gathering** (8 tools)
   - Web search, Wikipedia, arXiv, news, GitHub, YouTube, weather, web scraping

2. **Computation** (3 tools)
   - Math calculations, Python execution, system commands

3. **Data Operations** (3 tools)
   - File operations, API requests, database queries

4. **Analysis** (4 tools)
   - Image analysis, text analysis, code analysis, translation

5. **Generation** (2 tools)
   - Code generation, data visualization

**Tool Interface**:
```python
def tool_name(param1: str, param2: int) -> Dict[str, Any]:
    """Tool description."""
    try:
        result = do_work(param1, param2)
        return {
            "result": result,
            "status": "success"
        }
    except Exception as e:
        return {
            "error": str(e),
            "status": "failed"
        }
```

### 3. Memory System

**Three-Tier Architecture**:

```
┌─────────────────────────────────────┐
│        SHORT-TERM MEMORY            │
│  • Last 50 interactions             │
│  • Recent context                   │
│  • Auto-pruning                     │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│        LONG-TERM MEMORY             │
│  • Important facts                  │
│  • Key learnings                    │
│  • Timestamped entries              │
└─────────────────────────────────────┘
                 ↓
┌─────────────────────────────────────┐
│        KNOWLEDGE BASE               │
│  • Topic-organized                  │
│  • Accumulated information          │
│  • Queryable by topic               │
└─────────────────────────────────────┘
```

### 4. Planning System

**Planning Algorithm**:

1. **Goal Analysis**
   - Parse user intent
   - Identify required information
   - Determine complexity

2. **Tool Selection**
   - Match requirements to tools
   - Consider tool capabilities
   - Optimize tool usage

3. **Task Graph Creation**
   - Break goal into steps
   - Identify dependencies
   - Order tasks efficiently

4. **Execution Strategy**
   - Parallel execution where possible
   - Sequential for dependencies
   - Error handling and fallbacks

**Example Plan**:
```json
[
  {
    "step": 1,
    "description": "Search web for latest AI news",
    "tool": "web_search",
    "parameters": {"query": "latest AI breakthroughs 2024"},
    "dependencies": []
  },
  {
    "step": 2,
    "description": "Search academic papers",
    "tool": "arxiv_search",
    "parameters": {"query": "artificial intelligence"},
    "dependencies": []
  },
  {
    "step": 3,
    "description": "Synthesize findings",
    "tool": "reasoning",
    "parameters": {"context": "$step_1,$step_2"},
    "dependencies": [1, 2]
  }
]
```

## Execution Flow

### Task Execution

```
┌─────────────────────────────────────┐
│         Task Queue                  │
│  [Task1, Task2, Task3, Task4]       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│    Dependency Checker               │
│  • Check if dependencies met        │
│  • Wait if needed                   │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│    Tool Executor                    │
│  • Resolve parameters               │
│  • Call tool function               │
│  • Handle errors                    │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│    Result Collector                 │
│  • Store result                     │
│  • Update memory                    │
│  • Log execution                    │
└─────────────────────────────────────┘
```

### Parameter Resolution

Tasks can reference previous results:

```python
# Task 1 returns: {"url": "https://example.com"}
# Task 2 can use: {"url": "$step_1"}
# Resolved to: {"url": "https://example.com"}
```

## Integration Points

### External APIs

```
┌─────────────────────────────────────┐
│         External Services           │
├─────────────────────────────────────┤
│  • Google Gemini AI                 │
│  • DuckDuckGo Search                │
│  • Wikipedia API                    │
│  • arXiv API                        │
│  • OpenWeatherMap API               │
│  • NewsAPI                          │
│  • YouTube Data API                 │
│  • GitHub API                       │
└─────────────────────────────────────┘
```

### Configuration

```
.env file
    ↓
config.py (loads environment)
    ↓
Components (use config values)
```

## Error Handling

### Multi-Level Error Handling

```
Tool Level
    ↓ (if fails)
Task Level (retry/fallback)
    ↓ (if fails)
Plan Level (adjust strategy)
    ↓ (if fails)
Agent Level (graceful degradation)
    ↓
User Notification
```

## Performance Optimization

### Parallel Execution

```
Task Graph:
    Task1 ──┐
            ├──→ Task4
    Task2 ──┤
            │
    Task3 ──┘

Execution:
    [Task1, Task2, Task3] → Execute in parallel
    Task4 → Execute after all complete
```

### Caching Strategy

```
┌─────────────────────────────────────┐
│         Knowledge Base              │
│  • Cache API responses              │
│  • Store computed results           │
│  • Reuse when possible              │
└─────────────────────────────────────┘
```

## Security Architecture

### Sandboxing

```
┌─────────────────────────────────────┐
│      Restricted Execution           │
│                                     │
│  python_exec:                       │
│    • Limited builtins               │
│    • No file system access          │
│    • Timeout protection             │
│                                     │
│  system_cmd:                        │
│    • User confirmation required     │
│    • Command validation             │
│    • Output sanitization            │
└─────────────────────────────────────┘
```

### API Key Management

```
.env (not in version control)
    ↓
Environment variables
    ↓
config.py (secure loading)
    ↓
Components (use, never log)
```

## Extensibility

### Adding New Tools

1. Create function in `tools.py`
2. Register in `ToolRegistry`
3. Agent automatically discovers and uses

### Adding New Capabilities

1. **New Memory Type**: Extend `AgentMemory`
2. **New Planning Strategy**: Extend `AgentPlanner`
3. **New Tool Category**: Add to `ToolRegistry`
4. **New Interface**: Extend `jarvis.py`

## Monitoring & Debugging

### Logging Levels

```
Console Output:
    • User messages (always)
    • Agent thinking (cyan)
    • Tool execution (dim)
    • Errors (red)
    • Warnings (yellow)
    • Success (green)
```

### Debug Mode

```python
# Enable verbose logging
console.print(f"[dim]Debug: {info}[/dim]")

# Track execution
memory.add_short_term({
    "type": "debug",
    "info": execution_details
})
```

## Future Architecture

### Planned Enhancements

1. **Persistent Memory**
   ```
   SQLite/PostgreSQL
       ↓
   Long-term storage
       ↓
   Cross-session memory
   ```

2. **Multi-Agent System**
   ```
   Main Agent
       ↓
   ┌───┴───┬───────┬────────┐
   │       │       │        │
   Research Code  Analysis Data
   Agent   Agent  Agent    Agent
   ```

3. **Learning System**
   ```
   User Feedback
       ↓
   Reinforcement Learning
       ↓
   Improved Planning
   ```

4. **Visual Interface**
   ```
   Web Dashboard
       ↓
   Real-time Plan Visualization
       ↓
   Interactive Control
   ```

---

**This architecture enables JARVIS to autonomously gather information from across the world, reason about it, and take intelligent action.**
