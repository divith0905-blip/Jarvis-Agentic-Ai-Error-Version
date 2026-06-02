"""
tools.py — All tools available to the agentic AI for gathering world knowledge.

Each tool is a function that the agent can call autonomously to gather information,
perform computations, or interact with external systems.
"""

import os
import json
import subprocess
import requests
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta
import config
from rich.console import Console

console = Console()


# ══════════════════════════════════════════════════════════════════════════════
# WEB & INFORMATION GATHERING TOOLS
# ══════════════════════════════════════════════════════════════════════════════

def web_search(query: str, num_results: int = 5) -> Dict[str, Any]:
    """
    Search the web using multiple search engines and APIs.
    Returns current information from across the internet.
    """
    console.print(f"[dim]  🔍 Searching web for: {query}[/dim]")
    
    results = []
    
    # Try DuckDuckGo API (no key needed)
    try:
        url = "https://api.duckduckgo.com/"
        params = {"q": query, "format": "json", "no_html": 1}
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data.get("AbstractText"):
            results.append({
                "source": "DuckDuckGo",
                "title": data.get("Heading", query),
                "snippet": data["AbstractText"],
                "url": data.get("AbstractURL", "")
            })
        
        # Add related topics
        for topic in data.get("RelatedTopics", [])[:num_results]:
            if isinstance(topic, dict) and "Text" in topic:
                results.append({
                    "source": "DuckDuckGo",
                    "title": topic.get("FirstURL", "").split("/")[-1].replace("_", " "),
                    "snippet": topic["Text"],
                    "url": topic.get("FirstURL", "")
                })
    except Exception as e:
        console.print(f"[yellow]DuckDuckGo search failed: {e}[/yellow]")
    
    # Try Wikipedia API as backup
    if len(results) < 2:
        try:
            wiki_result = wikipedia_search(query)
            if wiki_result.get("summary"):
                results.append({
                    "source": "Wikipedia",
                    "title": wiki_result["title"],
                    "snippet": wiki_result["summary"][:300],
                    "url": wiki_result["url"]
                })
        except:
            pass
    
    return {
        "query": query,
        "results": results,
        "count": len(results),
        "timestamp": datetime.now().isoformat()
    }


def web_scrape(url: str) -> Dict[str, Any]:
    """
    Extract content from a specific URL.
    Useful for reading articles, documentation, or web pages.
    """
    console.print(f"[dim]  📄 Scraping: {url}[/dim]")
    
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # Basic text extraction (in production, use BeautifulSoup)
        from html.parser import HTMLParser
        
        class TextExtractor(HTMLParser):
            def __init__(self):
                super().__init__()
                self.text = []
            
            def handle_data(self, data):
                if data.strip():
                    self.text.append(data.strip())
        
        parser = TextExtractor()
        parser.feed(response.text)
        content = " ".join(parser.text)
        
        return {
            "url": url,
            "content": content[:5000],  # First 5000 chars
            "length": len(content),
            "status": "success"
        }
    
    except Exception as e:
        return {
            "url": url,
            "error": str(e),
            "status": "failed"
        }


def wikipedia_search(query: str) -> Dict[str, Any]:
    """
    Search Wikipedia for encyclopedic knowledge.
    Returns summary, full content, and related links.
    """
    console.print(f"[dim]  📚 Wikipedia: {query}[/dim]")
    
    try:
        # Search for page
        search_url = "https://en.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json",
            "utf8": 1
        }
        
        response = requests.get(search_url, params=search_params, timeout=10)
        data = response.json()
        
        if not data["query"]["search"]:
            return {"error": "No results found"}
        
        # Get first result
        page_title = data["query"]["search"][0]["title"]
        
        # Get page content
        content_params = {
            "action": "query",
            "prop": "extracts|info",
            "exintro": True,
            "explaintext": True,
            "inprop": "url",
            "titles": page_title,
            "format": "json",
            "utf8": 1
        }
        
        response = requests.get(search_url, params=content_params, timeout=10)
        data = response.json()
        
        page = next(iter(data["query"]["pages"].values()))
        
        return {
            "title": page.get("title", ""),
            "summary": page.get("extract", "")[:1000],
            "url": page.get("fullurl", ""),
            "page_id": page.get("pageid", "")
        }
    
    except Exception as e:
        return {"error": str(e)}


def news_search(query: str, days: int = 7) -> Dict[str, Any]:
    """
    Search for latest news articles.
    Returns recent news from the past N days.
    """
    console.print(f"[dim]  📰 News search: {query}[/dim]")
    
    # Using NewsAPI (requires API key) or fallback to web search
    news_api_key = os.getenv("NEWS_API_KEY", "")
    
    if news_api_key and news_api_key != "your_news_api_key_here":
        try:
            url = "https://newsapi.org/v2/everything"
            from_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
            
            params = {
                "q": query,
                "from": from_date,
                "sortBy": "publishedAt",
                "language": "en",
                "apiKey": news_api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            articles = []
            for article in data.get("articles", [])[:10]:
                articles.append({
                    "title": article.get("title", ""),
                    "description": article.get("description", ""),
                    "url": article.get("url", ""),
                    "source": article.get("source", {}).get("name", ""),
                    "published": article.get("publishedAt", "")
                })
            
            return {
                "query": query,
                "articles": articles,
                "count": len(articles)
            }
        
        except Exception as e:
            console.print(f"[yellow]NewsAPI failed: {e}[/yellow]")
    
    # Fallback to web search
    return web_search(f"{query} news")


def arxiv_search(query: str, max_results: int = 5) -> Dict[str, Any]:
    """
    Search academic papers on arXiv.
    Returns research papers and abstracts.
    """
    console.print(f"[dim]  🎓 arXiv search: {query}[/dim]")
    
    try:
        url = "http://export.arxiv.org/api/query"
        params = {
            "search_query": f"all:{query}",
            "start": 0,
            "max_results": max_results,
            "sortBy": "relevance",
            "sortOrder": "descending"
        }
        
        response = requests.get(url, params=params, timeout=15)
        
        # Parse XML response (basic parsing)
        import xml.etree.ElementTree as ET
        root = ET.fromstring(response.content)
        
        papers = []
        for entry in root.findall("{http://www.w3.org/2005/Atom}entry"):
            title = entry.find("{http://www.w3.org/2005/Atom}title").text.strip()
            summary = entry.find("{http://www.w3.org/2005/Atom}summary").text.strip()
            link = entry.find("{http://www.w3.org/2005/Atom}id").text.strip()
            published = entry.find("{http://www.w3.org/2005/Atom}published").text.strip()
            
            authors = [author.find("{http://www.w3.org/2005/Atom}name").text 
                      for author in entry.findall("{http://www.w3.org/2005/Atom}author")]
            
            papers.append({
                "title": title,
                "summary": summary[:500],
                "url": link,
                "authors": authors,
                "published": published
            })
        
        return {
            "query": query,
            "papers": papers,
            "count": len(papers)
        }
    
    except Exception as e:
        return {"error": str(e)}


def github_search(query: str, search_type: str = "repositories") -> Dict[str, Any]:
    """
    Search GitHub for repositories, code, or issues.
    """
    console.print(f"[dim]  💻 GitHub search: {query}[/dim]")
    
    try:
        url = f"https://api.github.com/search/{search_type}"
        params = {"q": query, "per_page": 5}
        
        headers = {"Accept": "application/vnd.github.v3+json"}
        github_token = os.getenv("GITHUB_TOKEN", "")
        if github_token:
            headers["Authorization"] = f"token {github_token}"
        
        response = requests.get(url, params=params, headers=headers, timeout=10)
        data = response.json()
        
        items = []
        for item in data.get("items", []):
            if search_type == "repositories":
                items.append({
                    "name": item.get("full_name", ""),
                    "description": item.get("description", ""),
                    "url": item.get("html_url", ""),
                    "stars": item.get("stargazers_count", 0),
                    "language": item.get("language", "")
                })
            elif search_type == "code":
                items.append({
                    "name": item.get("name", ""),
                    "path": item.get("path", ""),
                    "url": item.get("html_url", ""),
                    "repository": item.get("repository", {}).get("full_name", "")
                })
        
        return {
            "query": query,
            "type": search_type,
            "items": items,
            "count": len(items)
        }
    
    except Exception as e:
        return {"error": str(e)}


def youtube_search(query: str, max_results: int = 5) -> Dict[str, Any]:
    """
    Search YouTube for videos.
    """
    console.print(f"[dim]  🎥 YouTube search: {query}[/dim]")
    
    # Note: Full implementation requires YouTube Data API key
    # This is a simplified version
    
    youtube_key = os.getenv("YOUTUBE_API_KEY", "")
    
    if youtube_key and youtube_key != "your_youtube_api_key_here":
        try:
            url = "https://www.googleapis.com/youtube/v3/search"
            params = {
                "part": "snippet",
                "q": query,
                "type": "video",
                "maxResults": max_results,
                "key": youtube_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            videos = []
            for item in data.get("items", []):
                snippet = item.get("snippet", {})
                videos.append({
                    "title": snippet.get("title", ""),
                    "description": snippet.get("description", ""),
                    "channel": snippet.get("channelTitle", ""),
                    "url": f"https://youtube.com/watch?v={item['id']['videoId']}",
                    "published": snippet.get("publishedAt", "")
                })
            
            return {
                "query": query,
                "videos": videos,
                "count": len(videos)
            }
        
        except Exception as e:
            console.print(f"[yellow]YouTube API failed: {e}[/yellow]")
    
    # Fallback
    return {
        "query": query,
        "message": "YouTube API key not configured. Add YOUTUBE_API_KEY to .env",
        "search_url": f"https://youtube.com/results?search_query={query.replace(' ', '+')}"
    }


def weather_api(location: str) -> Dict[str, Any]:
    """
    Get current weather and forecast for a location.
    """
    console.print(f"[dim]  🌤️ Weather: {location}[/dim]")
    
    if not config.WEATHER_API_KEY or config.WEATHER_API_KEY == "your_weather_api_key_here":
        return {"error": "Weather API key not configured"}
    
    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": location,
            "appid": config.WEATHER_API_KEY,
            "units": "metric"
        }
        
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if response.status_code != 200:
            return {"error": data.get("message", "Weather lookup failed")}
        
        return {
            "location": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "description": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"],
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        return {"error": str(e)}


# ══════════════════════════════════════════════════════════════════════════════
# COMPUTATION & EXECUTION TOOLS
# ══════════════════════════════════════════════════════════════════════════════

def calculate_math(expression: str) -> Dict[str, Any]:
    """
    Perform mathematical calculations safely.
    """
    console.print(f"[dim]  🔢 Calculate: {expression}[/dim]")
    
    try:
        # Safe evaluation
        import ast
        import operator
        
        ops = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.USub: operator.neg,
        }
        
        def eval_expr(node):
            if isinstance(node, ast.Num):
                return node.n
            elif isinstance(node, ast.BinOp):
                return ops[type(node.op)](eval_expr(node.left), eval_expr(node.right))
            elif isinstance(node, ast.UnaryOp):
                return ops[type(node.op)](eval_expr(node.operand))
            else:
                raise ValueError("Unsupported operation")
        
        result = eval_expr(ast.parse(expression, mode='eval').body)
        
        return {
            "expression": expression,
            "result": result,
            "status": "success"
        }
    
    except Exception as e:
        return {
            "expression": expression,
            "error": str(e),
            "status": "failed"
        }


def python_execute(code: str) -> Dict[str, Any]:
    """
    Execute Python code safely in a restricted environment.
    """
    console.print(f"[dim]  🐍 Executing Python code[/dim]")
    
    try:
        # Create restricted globals
        restricted_globals = {
            "__builtins__": {
                "print": print,
                "len": len,
                "range": range,
                "str": str,
                "int": int,
                "float": float,
                "list": list,
                "dict": dict,
                "sum": sum,
                "max": max,
                "min": min,
            }
        }
        
        # Capture output
        from io import StringIO
        import sys
        
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        exec(code, restricted_globals)
        
        output = sys.stdout.getvalue()
        sys.stdout = old_stdout
        
        return {
            "code": code,
            "output": output,
            "status": "success"
        }
    
    except Exception as e:
        return {
            "code": code,
            "error": str(e),
            "status": "failed"
        }


def system_command(command: str) -> Dict[str, Any]:
    """
    Execute system commands (use with caution).
    """
    console.print(f"[dim]  ⚙️ System command: {command}[/dim]")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return {
            "command": command,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "return_code": result.returncode,
            "status": "success" if result.returncode == 0 else "failed"
        }
    
    except Exception as e:
        return {
            "command": command,
            "error": str(e),
            "status": "failed"
        }


# ══════════════════════════════════════════════════════════════════════════════
# DATA OPERATIONS TOOLS
# ══════════════════════════════════════════════════════════════════════════════

def file_operations(operation: str, path: str, content: str = "") -> Dict[str, Any]:
    """
    Read, write, or list files.
    """
    console.print(f"[dim]  📁 File {operation}: {path}[/dim]")
    
    try:
        if operation == "read":
            with open(path, "r", encoding="utf-8") as f:
                data = f.read()
            return {"path": path, "content": data, "status": "success"}
        
        elif operation == "write":
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            return {"path": path, "status": "success"}
        
        elif operation == "list":
            if os.path.isdir(path):
                files = os.listdir(path)
                return {"path": path, "files": files, "count": len(files), "status": "success"}
            else:
                return {"path": path, "error": "Not a directory", "status": "failed"}
        
        else:
            return {"error": f"Unknown operation: {operation}", "status": "failed"}
    
    except Exception as e:
        return {"path": path, "error": str(e), "status": "failed"}


def database_query(query: str) -> Dict[str, Any]:
    """
    Execute database queries (placeholder - implement based on your DB).
    """
    console.print(f"[dim]  🗄️ Database query[/dim]")
    return {"message": "Database tool not yet implemented", "query": query}


def api_request(url: str, method: str = "GET", data: Optional[Dict] = None) -> Dict[str, Any]:
    """
    Make HTTP API requests.
    """
    console.print(f"[dim]  🌐 API {method}: {url}[/dim]")
    
    try:
        if method.upper() == "GET":
            response = requests.get(url, timeout=15)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, timeout=15)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data, timeout=15)
        elif method.upper() == "DELETE":
            response = requests.delete(url, timeout=15)
        else:
            return {"error": f"Unsupported method: {method}"}
        
        return {
            "url": url,
            "method": method,
            "status_code": response.status_code,
            "data": response.json() if response.headers.get("content-type", "").startswith("application/json") else response.text,
            "status": "success"
        }
    
    except Exception as e:
        return {"url": url, "error": str(e), "status": "failed"}


# ══════════════════════════════════════════════════════════════════════════════
# ANALYSIS & GENERATION TOOLS
# ══════════════════════════════════════════════════════════════════════════════

def image_analysis(image_path: str, query: str = "describe this image") -> Dict[str, Any]:
    """
    Analyze images using vision AI (requires Gemini Vision or similar).
    """
    console.print(f"[dim]  🖼️ Analyzing image: {image_path}[/dim]")
    
    try:
        from google import genai
        from google.genai import types
        import PIL.Image
        
        client = genai.Client(api_key=config.GEMINI_API_KEY)
        image = PIL.Image.open(image_path)
        
        response = client.models.generate_content(
            model="models/gemini-2.0-flash-exp",
            contents=[query, image]
        )
        
        return {
            "image_path": image_path,
            "query": query,
            "analysis": response.text,
            "status": "success"
        }
    
    except Exception as e:
        return {"image_path": image_path, "error": str(e), "status": "failed"}


def text_analysis(text: str, analysis_type: str = "sentiment") -> Dict[str, Any]:
    """
    Analyze text for sentiment, entities, keywords, etc.
    """
    console.print(f"[dim]  📝 Text analysis: {analysis_type}[/dim]")
    
    # Simple implementation - can be enhanced with NLP libraries
    result = {
        "text": text[:200],
        "analysis_type": analysis_type,
        "length": len(text),
        "word_count": len(text.split())
    }
    
    if analysis_type == "sentiment":
        # Basic sentiment (can use TextBlob or similar)
        positive_words = ["good", "great", "excellent", "amazing", "wonderful", "fantastic"]
        negative_words = ["bad", "terrible", "awful", "horrible", "poor", "worst"]
        
        text_lower = text.lower()
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        if pos_count > neg_count:
            result["sentiment"] = "positive"
        elif neg_count > pos_count:
            result["sentiment"] = "negative"
        else:
            result["sentiment"] = "neutral"
        
        result["positive_indicators"] = pos_count
        result["negative_indicators"] = neg_count
    
    return result


def translation(text: str, target_lang: str = "es") -> Dict[str, Any]:
    """
    Translate text to another language.
    """
    console.print(f"[dim]  🌍 Translating to {target_lang}[/dim]")
    
    # Using Gemini for translation
    try:
        from google import genai
        from google.genai import types
        
        client = genai.Client(api_key=config.GEMINI_API_KEY)
        
        prompt = f"Translate the following text to {target_lang}. Return ONLY the translation:\n\n{text}"
        
        response = client.models.generate_content(
            model="models/gemini-2.0-flash-exp",
            contents=prompt
        )
        
        return {
            "original": text,
            "target_language": target_lang,
            "translation": response.text.strip(),
            "status": "success"
        }
    
    except Exception as e:
        return {"error": str(e), "status": "failed"}


def code_analysis(code: str, language: str = "python") -> Dict[str, Any]:
    """
    Analyze code for bugs, complexity, style issues.
    """
    console.print(f"[dim]  🔍 Analyzing {language} code[/dim]")
    
    import brain
    analysis = brain.review_code(code)
    
    return {
        "language": language,
        "code_length": len(code),
        "lines": len(code.splitlines()),
        "analysis": analysis,
        "status": "success"
    }


def code_generation(description: str, language: str = "python") -> Dict[str, Any]:
    """
    Generate code from natural language description.
    """
    console.print(f"[dim]  💻 Generating {language} code[/dim]")
    
    import brain
    code = brain.write_code(description, language)
    
    return {
        "description": description,
        "language": language,
        "code": code,
        "status": "success"
    }


def data_visualization(data: Any, chart_type: str = "bar") -> Dict[str, Any]:
    """
    Create data visualizations (placeholder - requires matplotlib/plotly).
    """
    console.print(f"[dim]  📊 Creating {chart_type} chart[/dim]")
    
    return {
        "message": "Visualization tool not yet fully implemented",
        "chart_type": chart_type,
        "data_preview": str(data)[:100]
    }
