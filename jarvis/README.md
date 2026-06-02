# JARVIS — Just A Rather Very Intelligent System

A voice-activated **Agentic AI** assistant inspired by Iron Man's JARVIS, built in Python.

## 🚀 What's New: Agentic AI

JARVIS is now a **fully autonomous agentic AI system** that can:

- 🧠 **Autonomous Planning** — breaks down complex goals into actionable steps
- 🌍 **World Knowledge** — searches web, Wikipedia, arXiv, GitHub, news, and more
- 🛠️ **Tool Orchestration** — uses 20+ tools autonomously to gather information
- 🎯 **Multi-Step Execution** — completes complex tasks end-to-end
- 💾 **Memory & Learning** — remembers context and accumulates knowledge
- 🔄 **Adaptive Reasoning** — adjusts strategies based on results

**[📖 Read the Complete Agentic AI Guide](AGENTIC_AI_GUIDE.md)**

## Core Features

- 🎙️ **Voice input** — speak naturally, Jarvis listens
- 🔊 **Voice output** — responds with text-to-speech
- 🧠 **AI brain** — powered by Google Gemini for intelligent conversation
- 🤖 **Agentic AI** — autonomous planning and execution
- 🌐 **Web search** — real-time information from the internet
- 📚 **Knowledge gathering** — Wikipedia, arXiv, news, GitHub
- ⏰ **Time & date** — instant answers
- 🌤️ **Live weather** — powered by OpenWeatherMap
- 💻 **System info** — CPU, memory, disk, battery
- 🚀 **Open apps** — launch applications by voice
- 📸 **Screenshots** — take and save screenshots
- 💬 **Conversation memory** — remembers context across turns
- 🔧 **20+ Tools** — computation, analysis, code generation, and more

## Quick Start

```bash
# 1. Run setup (installs deps + creates .env)
python setup.py

# 2. Add your Gemini API key to .env
# Get free key: https://aistudio.google.com/app/apikey

# 3. Start Jarvis
python jarvis.py           # web UI mode
python jarvis.py --voice   # voice mode
python jarvis.py --text    # text mode (no mic needed)
```

## Agentic AI Examples

### Research & Investigation
```
"Research the latest developments in quantum computing and compare IBM vs Google"
"Investigate the causes of climate change and gather data from scientific papers"
"Find out everything about the James Webb Space Telescope"
```

### Multi-Step Analysis
```
"Search for Python web frameworks, compare their features, and recommend the best one"
"Gather news about AI regulation, analyze sentiment, and summarize key points"
"Find the top 5 machine learning papers from arXiv this month and explain them"
```

### Code & Development
```
"Create a Python script that analyzes sentiment in text and visualizes results"
"Build a weather dashboard that shows forecasts for multiple cities"
"Generate a REST API for a todo list application"
```

### Data Gathering
```
"Collect weather data for New York over the past week and predict tomorrow"
"Search GitHub for popular React projects and analyze their code quality"
"Find the latest news about SpaceX and technical details from Wikipedia"
```

## Requirements

- Python 3.10+
- Google Gemini API key (free at https://aistudio.google.com/app/apikey)
- Internet connection (for agentic AI features)
- Microphone (for voice mode, optional)

### Optional API Keys (Enhance Capabilities)

- **OpenWeatherMap** — weather data (free at https://openweathermap.org/api)
- **NewsAPI** — latest news (free at https://newsapi.org/)
- **YouTube Data API** — video search (https://console.cloud.google.com/)
- **GitHub Token** — enhanced code search (https://github.com/settings/tokens)

### PyAudio on Windows

PyAudio can be tricky on Windows. If `pip install pyaudio` fails:

```bash
pip install pipwin
pipwin install pyaudio
```

## Configuration

Edit `.env` to set your API keys and preferences:

```env
GEMINI_API_KEY=your_key_here
WEATHER_API_KEY=your_key_here
NEWS_API_KEY=your_key_here
YOUTUBE_API_KEY=your_key_here
GITHUB_TOKEN=your_token_here
USER_NAME=Sir
```

Edit `config.py` to tune voice speed, AI model, wake word, etc.

## Agentic AI Commands

| Command | Action |
|---------|--------|
| "agent mode" | Activate agentic AI explicitly |
| "agent status" | Show agent status and memory |
| "research X" | Autonomous multi-step research |
| "investigate X" | Deep investigation with tools |
| "compare X and Y" | Multi-source comparison |
| "analyze X" | Comprehensive analysis |
| "create X" | Generate code/content |
| "find out about X" | Gather information from multiple sources |

## Voice Commands

| Say | Action |
|-----|--------|
| "What time is it?" | Current time |
| "What's the date?" | Today's date |
| "Weather in New York" | Live weather |
| "Open Chrome" | Launch browser |
| "Search for Python tutorials" | Google search |
| "What is quantum computing?" | Wikipedia summary |
| "System info" | CPU/memory/disk stats |
| "Battery" | Battery level |
| "Screenshot" | Capture screen |
| "Clear history" | Reset AI memory |
| "Goodbye" | Shut down |

Anything not matched by a built-in skill is sent to GPT.

## Project Structure

```
jarvis/
├── jarvis.py           # Main entry point
├── agent_core.py       # 🤖 Agentic AI system (NEW)
├── tools.py            # 🛠️ 20+ tools for world knowledge (NEW)
├── brain.py            # Google Gemini AI integration
├── voice.py            # Speech recognition + TTS
├── skills.py           # Built-in command handlers
├── config.py           # All settings
├── ui.py               # Terminal display (Rich)
├── server.py           # Web UI server
├── setup.py            # First-time setup script
├── requirements.txt    # Dependencies
├── .env                # Your API keys (not committed)
├── README.md           # This file
└── AGENTIC_AI_GUIDE.md # 📖 Complete agentic AI documentation
```

## How Agentic AI Works

1. **You give a complex goal**: "Research quantum computing developments"

2. **Agent creates a plan**:
   - Step 1: Search web for latest quantum computing news
   - Step 2: Search arXiv for recent papers
   - Step 3: Search Wikipedia for background
   - Step 4: Compare findings and synthesize

3. **Agent executes autonomously**:
   - Uses web_search tool → gathers current info
   - Uses arxiv_search tool → finds research papers
   - Uses wikipedia tool → gets encyclopedic knowledge
   - Uses reasoning → compares and analyzes

4. **Agent delivers comprehensive answer**:
   - Synthesizes all gathered information
   - Provides sources and citations
   - Stores knowledge for future reference

**[📖 Read the Complete Guide](AGENTIC_AI_GUIDE.md)** for architecture, examples, and advanced features.

## Available Tools

The agent has access to 20+ tools:

**Information Gathering**: web_search, web_scrape, wikipedia, news_search, arxiv_search, github_search, youtube_search, weather

**Computation**: calculate, python_exec, system_cmd

**Data Operations**: file_ops, api_request, database_query

**Analysis**: image_analysis, text_analysis, translation, code_analysis

**Generation**: code_gen, data_visualization

## Installation

### 1. Clone or Download
```bash
git clone <your-repo-url>
cd jarvis
```

### 2. Run Setup
```bash
python setup.py
```

This will:
- Install all dependencies
- Create `.env` file
- Guide you through API key setup

### 3. Add API Keys

Edit `.env` and add your Gemini API key (required):
```env
GEMINI_API_KEY=your_key_here
```

Get free key: https://aistudio.google.com/app/apikey

### 4. Run JARVIS
```bash
python jarvis.py           # Web UI (default)
python jarvis.py --voice   # Voice mode
python jarvis.py --text    # Text mode
```

## Advanced Usage

### Agentic Mode

The agent automatically activates for complex queries containing keywords like:
- research, investigate, analyze, compare
- find out, learn about, gather information
- create, build, develop
- comprehensive, detailed, everything about

Or activate explicitly:
```
agent mode
```

### Memory & Knowledge

JARVIS maintains:
- **Short-term memory**: Last 50 interactions
- **Long-term memory**: Important facts and learnings
- **Knowledge base**: Accumulated information by topic

Check status:
```
agent status
```

Clear memory:
```
clear history
```

### Custom Tools

Add your own tools in `tools.py`:

```python
def my_tool(param: str) -> Dict[str, Any]:
    """My custom tool."""
    # Your logic here
    return {"result": "success"}
```

Register in `ToolRegistry`:
```python
self.register("my_tool", my_tool,
             "Tool description",
             {"param": "parameter description"},
             "category")
```

## Troubleshooting

### "AI offline" or "API key invalid"
- Check `.env` file has valid `GEMINI_API_KEY`
- Get free key: https://aistudio.google.com/app/apikey
- Ensure no extra spaces in the key

### Tools not working
- Check internet connection
- Verify optional API keys in `.env`
- Review console for specific error messages

### Voice mode issues
- Install PyAudio: `pip install pipwin` then `pipwin install pyaudio`
- Use `--text` mode as fallback
- Check microphone permissions

### Agent not activating
- Use trigger keywords: "research", "investigate", "analyze"
- Or explicitly: "agent mode"
- Check console for errors

## Security

⚠️ **Important**:
- Never commit `.env` file to version control
- Be cautious with `system_cmd` tool (can execute any command)
- `python_exec` runs in restricted environment but still be careful
- Don't process sensitive data without proper safeguards
- Respect API rate limits and terms of service

## Contributing

Contributions welcome! Areas to enhance:
- Add more tools (APIs, services, integrations)
- Improve planning algorithms
- Add persistent memory (database)
- Create visual planning interface
- Enhance error handling
- Add more examples and documentation

## License

MIT License - feel free to use and modify!

## Credits

Inspired by Iron Man's JARVIS. Built with:
- Google Gemini AI
- Python 3.10+
- Rich (terminal UI)
- Requests (HTTP)
- PSUtil (system info)
- SpeechRecognition (voice input)
- Pyttsx3 (text-to-speech)

---

**🚀 Your JARVIS is now an autonomous agent with access to world knowledge. Ask complex questions, give multi-step goals, and watch it work!**

**[📖 Complete Agentic AI Guide](AGENTIC_AI_GUIDE.md)** | **[🔧 Tool Documentation](tools.py)** | **[🧠 Agent Core](agent_core.py)**
