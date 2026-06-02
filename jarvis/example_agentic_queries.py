"""
Example Agentic AI Queries

This file contains example queries that demonstrate the agentic AI capabilities.
Run these through JARVIS to see autonomous planning and execution in action.
"""

# ══════════════════════════════════════════════════════════════════════════════
# RESEARCH & INVESTIGATION
# ══════════════════════════════════════════════════════════════════════════════

RESEARCH_EXAMPLES = [
    # Multi-source research
    "Research the latest developments in quantum computing and compare the approaches of IBM and Google",
    
    # Academic investigation
    "Investigate recent breakthroughs in artificial intelligence by searching arXiv papers from the last 6 months",
    
    # Comprehensive topic exploration
    "Find out everything about the James Webb Space Telescope - its purpose, discoveries, and technical specifications",
    
    # Current events analysis
    "Gather information about the latest SpaceX launch including news coverage, technical details, and public reaction",
    
    # Scientific inquiry
    "Research the causes and effects of climate change using scientific papers and current data",
]

# ══════════════════════════════════════════════════════════════════════════════
# COMPARISON & ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

COMPARISON_EXAMPLES = [
    # Technology comparison
    "Compare Python web frameworks Django, Flask, and FastAPI - analyze their features, performance, and use cases",
    
    # Product analysis
    "Compare the latest iPhone and Samsung Galaxy flagship phones across specs, features, and reviews",
    
    # Programming language comparison
    "Analyze the differences between Rust and Go for systems programming",
    
    # Tool evaluation
    "Compare the top 5 machine learning frameworks and recommend the best one for beginners",
    
    # Service comparison
    "Compare AWS, Google Cloud, and Azure cloud platforms for hosting web applications",
]

# ══════════════════════════════════════════════════════════════════════════════
# CODE & DEVELOPMENT
# ══════════════════════════════════════════════════════════════════════════════

CODE_EXAMPLES = [
    # Application development
    "Create a Python script that fetches weather data, analyzes patterns, and visualizes the results",
    
    # API development
    "Build a REST API for a todo list application with CRUD operations",
    
    # Data analysis
    "Generate Python code that analyzes sentiment in text data and creates a visualization",
    
    # Web scraping
    "Create a web scraper that collects news headlines and categorizes them by topic",
    
    # Automation
    "Build a script that monitors system resources and sends alerts when thresholds are exceeded",
]

# ══════════════════════════════════════════════════════════════════════════════
# DATA GATHERING & SYNTHESIS
# ══════════════════════════════════════════════════════════════════════════════

DATA_EXAMPLES = [
    # Multi-source data collection
    "Gather weather data for New York, London, and Tokyo, compare them, and predict trends",
    
    # News aggregation
    "Collect the latest news about artificial intelligence from multiple sources and summarize key themes",
    
    # GitHub analysis
    "Search GitHub for popular React projects, analyze their code quality, and identify common patterns",
    
    # Academic synthesis
    "Find the top 10 machine learning papers from arXiv this month and explain their key contributions",
    
    # Market research
    "Gather information about electric vehicle manufacturers and analyze market trends",
]

# ══════════════════════════════════════════════════════════════════════════════
# LEARNING & EDUCATION
# ══════════════════════════════════════════════════════════════════════════════

LEARNING_EXAMPLES = [
    # Concept explanation
    "Learn about blockchain technology - how it works, use cases, and current implementations",
    
    # Tutorial creation
    "Create a comprehensive guide to getting started with machine learning in Python",
    
    # Technology overview
    "Explain quantum computing from basics to advanced concepts with real-world examples",
    
    # Best practices
    "Research and compile best practices for writing secure Python code",
    
    # Career guidance
    "Investigate career paths in data science - required skills, typical roles, and salary ranges",
]

# ══════════════════════════════════════════════════════════════════════════════
# CREATIVE & CONTENT
# ══════════════════════════════════════════════════════════════════════════════

CREATIVE_EXAMPLES = [
    # Content generation
    "Create a detailed blog post about the future of artificial intelligence based on current research",
    
    # Story development
    "Develop a science fiction story concept based on real quantum physics principles",
    
    # Educational content
    "Create an interactive tutorial for learning Python basics with examples and exercises",
    
    # Documentation
    "Generate comprehensive documentation for a REST API with examples and best practices",
    
    # Presentation
    "Create an outline for a presentation about renewable energy technologies",
]

# ══════════════════════════════════════════════════════════════════════════════
# PROBLEM SOLVING
# ══════════════════════════════════════════════════════════════════════════════

PROBLEM_SOLVING_EXAMPLES = [
    # Debugging
    "Analyze this error message and suggest solutions: 'ModuleNotFoundError: No module named requests'",
    
    # Optimization
    "Find ways to optimize Python code for processing large datasets",
    
    # Architecture
    "Design a scalable microservices architecture for an e-commerce platform",
    
    # Troubleshooting
    "Investigate why a web application is running slowly and suggest performance improvements",
    
    # Planning
    "Create a project plan for building a mobile app from concept to deployment",
]

# ══════════════════════════════════════════════════════════════════════════════
# REAL-WORLD SCENARIOS
# ══════════════════════════════════════════════════════════════════════════════

REAL_WORLD_EXAMPLES = [
    # Business intelligence
    "Research the current state of the cryptocurrency market and identify emerging trends",
    
    # Travel planning
    "Plan a 7-day trip to Japan including must-visit places, weather considerations, and cultural tips",
    
    # Health & wellness
    "Gather information about effective workout routines for beginners with scientific backing",
    
    # Home automation
    "Research smart home technologies and create a plan for automating a house",
    
    # Environmental
    "Investigate renewable energy options for residential use and compare their cost-effectiveness",
]

# ══════════════════════════════════════════════════════════════════════════════
# HOW TO USE
# ══════════════════════════════════════════════════════════════════════════════

def print_examples():
    """Print all example queries organized by category."""
    from rich.console import Console
    from rich.panel import Panel
    from rich.markdown import Markdown
    
    console = Console()
    
    categories = [
        ("🔬 Research & Investigation", RESEARCH_EXAMPLES),
        ("⚖️ Comparison & Analysis", COMPARISON_EXAMPLES),
        ("💻 Code & Development", CODE_EXAMPLES),
        ("📊 Data Gathering & Synthesis", DATA_EXAMPLES),
        ("📚 Learning & Education", LEARNING_EXAMPLES),
        ("✨ Creative & Content", CREATIVE_EXAMPLES),
        ("🔧 Problem Solving", PROBLEM_SOLVING_EXAMPLES),
        ("🌍 Real-World Scenarios", REAL_WORLD_EXAMPLES),
    ]
    
    console.print(Panel(
        "[bold cyan]Agentic AI Example Queries[/bold cyan]\n\n"
        "These examples demonstrate the autonomous capabilities of JARVIS.\n"
        "Copy any query and paste it into JARVIS to see it in action!",
        title="🤖 Examples",
        border_style="cyan"
    ))
    
    for category, examples in categories:
        console.print(f"\n[bold green]{category}[/bold green]\n")
        for i, example in enumerate(examples, 1):
            console.print(f"  {i}. [yellow]{example}[/yellow]")
    
    console.print("\n[dim]💡 Tip: The more specific your query, the better the results![/dim]\n")


if __name__ == "__main__":
    print_examples()
