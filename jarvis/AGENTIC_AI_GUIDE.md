# 🤖 Agentic AI System Guide

## What is Agentic AI?

Your JARVIS is now a **fully autonomous agentic AI system** that can:

- 🧠 **Think and Plan**: Break down complex goals into actionable steps
- 🔍 **Gather World Knowledge**: Search the web, Wikipedia, arXiv, GitHub, news, and more
- 🛠️ **Use Tools Autonomously**: Execute tools without manual intervention
- 📊 **Reason and Adapt**: Analyze results and adjust strategies
- 💾 **Remember and Learn**: Maintain memory across interactions
- 🎯 **Execute Multi-Step Tasks**: Complete complex objectives end-to-end

## How It Works

### 1. Autonomous Planning

When you give JARVIS a complex goal, it:
1. Analyzes the goal
2. Creates a multi-step plan
3. Identifies which tools to use
4. Determines dependencies between steps
5. Executes the plan autonomously
6. Synthesizes results into a comprehensive answer

### 2. Tool Arsenal

JARVIS has access to 20+ tools across multiple categories:

#### 🌐 Information Gathering
- **web_search**: Search the entire web for current information
- **web_scrape**: Extract content from specific URLs
- **wikipedia**: Access encyclopedic knowledge
- **news_search**: Get latest news articles
- **arxiv_search**: Search academic research papers
- **github_search**: Find repositories, code, and issues
- **youtube_search**: Search for videos
- **weather**: Get current weather and forecasts

#### 💻 Computation & Execution
- **calculate**: Perform mathematical calculations
- **python_exec**: Execute Python code safely
- **system_cmd**: Run system commands

#### 📁 Data Operations
- **file_ops**: Read, write, and list files
- **api_request**: Make HTTP API calls
- **database_query**: Query databases (extensible)

#### 🔬 Analysis & Generation
- **image_analysis**: Analyze images with AI vision
- **text_analysis**: Sentiment, entity, keyword analysis
- **translation**: Translate between languages
- **code_analysis**: Review code for bugs and improvements
- **code_gen**: Generate code from descriptions
- **visualize**: Create data visualizations

### 3. Memory System

JARVIS maintains three types of memory:

- **Short-term**: Recent interactions (last 50 entries)
- **Long-term**: Important facts and learnings
- **Knowledge Base**: Accumulated information by topic

## Usage Examples

### Example 1: Research Query

**You**: "Research the latest developments in quantum computing and compare the approaches of IBM and Google"

**JARVIS**:
1. Plans a multi-step research strategy
2. Searches web for "quantum computing latest developments"
3. Searches arXiv for recent papers
4. Searches news for IBM quantum computing
5. Searches news for Google quantum computing
6. Compares and synthesizes findings
7. Delivers comprehensive report

### Example 2: Code Development

**You**: "Create a Python script that analyzes sentiment in tweets and visualizes the results"

**JARVIS**:
1. Plans the implementation
2. Generates code for Twitter API integration
3. Generates sentiment analysis code
4. Generates visualization code
5. Reviews code for bugs
6. Delivers complete, working script

### Example 3: Multi-Source Investigation

**You**: "Find out everything about the latest SpaceX launch - news, technical details, and public reaction"

**JARVIS**:
1. Searches news for SpaceX launch
2. Searches Wikipedia for technical details
3. Searches YouTube for launch videos
4. Searches GitHub for related projects
5. Analyzes and compiles comprehensive report

### Example 4: Data Analysis

**You**: "Analyze the weather patterns in New York over the past week and predict tomorrow's weather"

**JARVIS**:
1. Gets current weather data
2. Searches for historical weather data
3. Analyzes patterns
4. Makes prediction based on data
5. Visualizes trends

## Commands

### Activate Agentic Mode
```
agent mode
```
Explicitly activates agentic AI capabilities (auto-activates for complex queries)

### Check Agent Status
```
agent status
```
Shows:
- Active goals
- Completed tasks
- Knowledge base size
- Available tools

### Complex Queries (Auto-triggers Agent)

Keywords that automatically activate agentic planning:
- "research"
- "find out"
- "learn about"
- "investigate"
- "compare"
- "analyze"
- "create"
- "build"
- "gather information"
- "collect data"
- "comprehensive"
- "detailed"
- "everything about"

## Configuration

### Required API Keys

**Gemini API** (Required for AI brain):
- Get free key: https://aistudio.google.com/app/apikey
- Add to `.env`: `GEMINI_API_KEY=your_key_here`

### Optional API Keys (Enhance Capabilities)

**OpenWeatherMap** (Weather data):
- Get free key: https://openweathermap.org/api
- Add to `.env`: `WEATHER_API_KEY=your_key_here`

**NewsAPI** (Latest news):
- Get free key: https://newsapi.org/
- Add to `.env`: `NEWS_API_KEY=your_key_here`

**YouTube Data API** (Video search):
- Get key: https://console.cloud.google.com/
- Add to `.env`: `YOUTUBE_API_KEY=your_key_here`

**GitHub Token** (Enhanced code search):
- Create token: https://github.com/settings/tokens
- Add to `.env`: `GITHUB_TOKEN=your_token_here`

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Input                            │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Agent Core (agent_core.py)                  │
│  • Determines if planning needed                         │
│  • Manages memory and context                            │
│  • Coordinates execution                                 │
└────────────────────┬────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         ▼                       ▼
┌──────────────────┐    ┌──────────────────┐
│  Simple Query    │    │  Complex Goal    │
│  (brain.py)      │    │  (Planner)       │
└──────────────────┘    └────────┬─────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │   Create Multi-Step    │
                    │   Plan with Tools      │
                    └────────┬───────────────┘
                             │
                             ▼
                    ┌────────────────────────┐
                    │   Tool Registry        │
                    │   (tools.py)           │
                    │   • 20+ tools          │
                    │   • Web search         │
                    │   • APIs               │
                    │   • Computation        │
                    │   • Analysis           │
                    └────────┬───────────────┘
                             │
                             ▼
                    ┌────────────────────────┐
                    │   Execute Plan         │
                    │   Step by Step         │
                    └────────┬───────────────┘
                             │
                             ▼
                    ┌────────────────────────┐
                    │   Synthesize Results   │
                    │   into Final Answer    │
                    └────────────────────────┘
```

## Advanced Features

### 1. Dependency Management

Tasks can depend on previous tasks:
```python
Task 1: Search for X
Task 2: Analyze results from Task 1  # Depends on Task 1
Task 3: Compare Task 1 and Task 2    # Depends on both
```

### 2. Parameter Resolution

Tasks can reference previous results:
```python
{
  "tool": "web_scrape",
  "parameters": {
    "url": "$step_1"  # Uses URL from step 1
  }
}
```

### 3. Adaptive Reasoning

If a tool fails, the agent can:
- Try alternative approaches
- Use reasoning to work around issues
- Synthesize partial results

### 4. Knowledge Accumulation

Information gathered is stored in the knowledge base:
```python
agent.memory.knowledge_base = {
  "quantum_computing": {
    "data": {...},
    "updated": "2024-01-15T10:30:00"
  },
  "spacex_launches": {
    "data": {...},
    "updated": "2024-01-15T11:00:00"
  }
}
```

## Extending the System

### Add New Tools

1. Create a new function in `tools.py`:
```python
def my_custom_tool(param1: str, param2: int) -> Dict[str, Any]:
    """Tool description."""
    console.print(f"[dim]  🔧 My tool: {param1}[/dim]")
    
    try:
        # Your tool logic here
        result = do_something(param1, param2)
        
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

2. Register it in `ToolRegistry._register_default_tools()`:
```python
self.register("my_tool", my_custom_tool,
             "Description of what it does",
             {"param1": "description", "param2": "description"},
             "category_name")
```

### Add New Categories

Tools are organized by category:
- `information`: Web search, APIs, data gathering
- `computation`: Math, code execution
- `system`: System commands, file operations
- `data`: File I/O, databases, APIs
- `analysis`: Text, image, code analysis
- `generation`: Code, content, visualization generation

## Best Practices

### 1. Be Specific
❌ "Tell me about AI"
✅ "Research the latest breakthroughs in large language models from 2024, including GPT-4, Claude, and Gemini"

### 2. Use Action Words
- "Research..."
- "Investigate..."
- "Compare..."
- "Analyze..."
- "Create..."
- "Find out..."

### 3. Provide Context
❌ "Weather"
✅ "Get the weather forecast for Tokyo for the next 3 days and compare it to historical averages"

### 4. Multi-Step Goals
The agent excels at complex, multi-step objectives:
- "Research X, then analyze Y, then create Z based on findings"
- "Gather data from A, B, and C, compare them, and visualize the results"

## Troubleshooting

### Agent Not Activating

If the agent doesn't activate for complex queries:
1. Use explicit command: `agent mode`
2. Use trigger keywords: "research", "investigate", "analyze"
3. Check logs for errors

### Tools Failing

If tools fail:
1. Check API keys in `.env`
2. Verify internet connection
3. Check tool-specific requirements
4. Review error messages in console

### Memory Issues

If memory grows too large:
1. Use `clear history` command
2. Restart JARVIS
3. Memory auto-prunes after 50 short-term entries

### Performance

For faster responses:
- Use specific queries (fewer steps needed)
- Ensure good internet connection
- Consider adding more API keys for redundancy

## Security Notes

⚠️ **Important Security Considerations**:

1. **Code Execution**: `python_exec` runs in a restricted environment, but be cautious
2. **System Commands**: `system_cmd` can execute any command - use carefully
3. **API Keys**: Never share your `.env` file or commit it to version control
4. **Web Scraping**: Respect robots.txt and rate limits
5. **Data Privacy**: Don't process sensitive data without proper safeguards

## Future Enhancements

Planned features:
- [ ] Long-term persistent memory (database)
- [ ] Learning from user feedback
- [ ] Multi-agent collaboration
- [ ] Voice-activated agentic mode
- [ ] Real-time web monitoring
- [ ] Custom tool marketplace
- [ ] Visual planning interface
- [ ] Integration with more APIs
- [ ] Advanced reasoning chains
- [ ] Self-improvement capabilities

## Support

For issues, questions, or contributions:
1. Check this guide first
2. Review error messages in console
3. Verify API keys and configuration
4. Check internet connectivity
5. Review `agent_core.py` and `tools.py` for customization

---

**Remember**: Your JARVIS is now an autonomous agent that can gather information from across the world, reason about it, and take action. Use it wisely! 🚀
