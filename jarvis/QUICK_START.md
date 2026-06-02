# 🚀 Quick Start Guide - Agentic AI JARVIS

## Installation (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get Gemini API Key (FREE)
1. Go to: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key

### 3. Configure
Create/edit `.env` file:
```env
GEMINI_API_KEY=paste_your_key_here
USER_NAME=Your Name
```

### 4. Run
```bash
python jarvis.py           # Web UI
python jarvis.py --text    # Text mode
python jarvis.py --voice   # Voice mode
```

## Test Installation
```bash
python test_agentic.py
```

## Your First Agentic Query

Try these in JARVIS:

### Simple Research
```
"Research the latest developments in artificial intelligence"
```

### Multi-Step Analysis
```
"Compare Python and JavaScript for web development, then recommend which to learn first"
```

### Code Generation
```
"Create a Python script that fetches weather data and displays it nicely"
```

### Data Gathering
```
"Find the top 5 machine learning papers from this month and summarize them"
```

## Key Commands

| Command | What It Does |
|---------|-------------|
| `agent mode` | Activate agentic AI |
| `agent status` | Show memory and tools |
| `clear history` | Reset memory |
| `help` | Show all commands |
| `goodbye` | Exit |

## Trigger Words

These words automatically activate agentic mode:
- **research**, **investigate**, **analyze**
- **compare**, **find out**, **learn about**
- **create**, **build**, **develop**
- **gather**, **collect**, **comprehensive**

## Example Queries

### 🔬 Research
```
"Investigate quantum computing breakthroughs from the last year"
"Research climate change causes using scientific papers"
"Find out everything about the James Webb Space Telescope"
```

### 💻 Code
```
"Create a REST API for a todo list"
"Build a web scraper for news headlines"
"Generate code that analyzes sentiment in text"
```

### 📊 Analysis
```
"Compare AWS, Google Cloud, and Azure"
"Analyze the latest trends in cryptocurrency"
"Compare React, Vue, and Angular frameworks"
```

### 🌍 Real-World
```
"Plan a 7-day trip to Japan with weather and cultural tips"
"Research electric vehicles and compare top models"
"Find the best workout routines backed by science"
```

## How It Works

1. **You ask** a complex question
2. **Agent plans** multiple steps
3. **Tools execute** autonomously:
   - Web search
   - Wikipedia
   - arXiv papers
   - GitHub code
   - News articles
   - Weather data
   - And 15+ more
4. **Agent synthesizes** comprehensive answer

## Available Tools

**Information**: web_search, wikipedia, news, arxiv, github, youtube, weather

**Computation**: calculate, python_exec, system_cmd

**Data**: file_ops, api_request

**Analysis**: image_analysis, text_analysis, code_analysis, translation

**Generation**: code_gen, data_visualization

## Optional Enhancements

Add these to `.env` for more capabilities:

```env
# Weather data
WEATHER_API_KEY=get_from_openweathermap.org

# Latest news
NEWS_API_KEY=get_from_newsapi.org

# YouTube search
YOUTUBE_API_KEY=get_from_console.cloud.google.com

# GitHub search
GITHUB_TOKEN=get_from_github.com/settings/tokens
```

## Troubleshooting

### "AI offline"
- Check `GEMINI_API_KEY` in `.env`
- Ensure no extra spaces
- Get new key if needed

### Tools not working
- Check internet connection
- Verify API keys
- Check console for errors

### Voice mode issues
```bash
pip install pipwin
pipwin install pyaudio
```

Or use text mode: `python jarvis.py --text`

## Next Steps

1. ✅ Run `python test_agentic.py` to verify setup
2. 📖 Read [AGENTIC_AI_GUIDE.md](AGENTIC_AI_GUIDE.md) for deep dive
3. 💡 Try [example_agentic_queries.py](example_agentic_queries.py) for ideas
4. 🛠️ Customize tools in `tools.py`
5. 🧠 Explore agent logic in `agent_core.py`

## Tips for Best Results

✅ **DO**:
- Be specific: "Research quantum computing developments in 2024"
- Use action words: research, investigate, compare, analyze
- Ask multi-step questions
- Request comprehensive information

❌ **DON'T**:
- Be too vague: "Tell me about AI"
- Ask yes/no questions for complex topics
- Expect instant results (planning takes time)

## Getting Help

1. Check error messages in console
2. Run `python test_agentic.py`
3. Read [AGENTIC_AI_GUIDE.md](AGENTIC_AI_GUIDE.md)
4. Verify API keys in `.env`
5. Check internet connection

## Example Session

```
You: research the latest AI breakthroughs

JARVIS: 
🧠 Planning: research the latest AI breakthroughs

📋 Execution Plan
1. Search web for "latest AI breakthroughs 2024"
   → web_search
2. Search arXiv for recent AI papers
   → arxiv_search
3. Search news for AI developments
   → news_search
4. Synthesize findings into comprehensive report
   → reasoning

🚀 Executing Plan...

▶ Step 1: Search web for "latest AI breakthroughs 2024"
  🔍 Searching web for: latest AI breakthroughs 2024
✓ Completed

▶ Step 2: Search arXiv for recent AI papers
  🎓 arXiv search: artificial intelligence breakthroughs
✓ Completed

▶ Step 3: Search news for AI developments
  📰 News search: AI breakthroughs
✓ Completed

▶ Step 4: Synthesize findings into comprehensive report
✓ Completed

📊 Final Synthesis
[Comprehensive report with findings from all sources]
```

---

**You're ready! Start with: `python jarvis.py --text`**

Then try: `"research quantum computing developments"`

🤖 **Your autonomous AI agent awaits!**
