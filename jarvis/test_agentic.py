"""
Test script for the Agentic AI system.

Run this to verify that the agentic AI components are working correctly.
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()


def test_imports():
    """Test that all required modules can be imported."""
    console.print("\n[bold cyan]Testing Imports...[/bold cyan]")
    
    try:
        import agent_core
        console.print("  ✓ agent_core imported successfully")
    except Exception as e:
        console.print(f"  ✗ Failed to import agent_core: {e}")
        return False
    
    try:
        import tools
        console.print("  ✓ tools imported successfully")
    except Exception as e:
        console.print(f"  ✗ Failed to import tools: {e}")
        return False
    
    try:
        import brain
        console.print("  ✓ brain imported successfully")
    except Exception as e:
        console.print(f"  ✗ Failed to import brain: {e}")
        return False
    
    try:
        import config
        console.print("  ✓ config imported successfully")
    except Exception as e:
        console.print(f"  ✗ Failed to import config: {e}")
        return False
    
    return True


def test_config():
    """Test configuration and API keys."""
    console.print("\n[bold cyan]Testing Configuration...[/bold cyan]")
    
    try:
        import config
        
        # Check Gemini API key
        if hasattr(config, 'GEMINI_API_KEY'):
            if config.GEMINI_API_KEY and config.GEMINI_API_KEY != "your_gemini_api_key_here":
                console.print("  ✓ Gemini API key configured")
            else:
                console.print("  ⚠ Gemini API key not configured (required for AI features)")
        else:
            console.print("  ✗ GEMINI_API_KEY not found in config")
            return False
        
        # Check optional keys
        optional_keys = [
            ('WEATHER_API_KEY', 'Weather'),
            ('NEWS_API_KEY', 'News'),
            ('YOUTUBE_API_KEY', 'YouTube'),
            ('GITHUB_TOKEN', 'GitHub')
        ]
        
        for key, name in optional_keys:
            if hasattr(config, key):
                value = getattr(config, key)
                if value and value != f"your_{key.lower()}":
                    console.print(f"  ✓ {name} API configured")
                else:
                    console.print(f"  ○ {name} API not configured (optional)")
        
        return True
    
    except Exception as e:
        console.print(f"  ✗ Configuration test failed: {e}")
        return False


def test_tool_registry():
    """Test that tools are registered correctly."""
    console.print("\n[bold cyan]Testing Tool Registry...[/bold cyan]")
    
    try:
        from agent_core import ToolRegistry
        
        registry = ToolRegistry()
        tools = registry.list_tools()
        
        console.print(f"  ✓ Tool registry initialized")
        console.print(f"  ✓ {len(tools)} tools registered")
        
        # Check key tools
        key_tools = [
            'web_search', 'wikipedia', 'weather', 'calculate',
            'python_exec', 'file_ops', 'code_gen'
        ]
        
        for tool in key_tools:
            if tool in tools:
                console.print(f"    • {tool} ✓")
            else:
                console.print(f"    • {tool} ✗ (missing)")
        
        return True
    
    except Exception as e:
        console.print(f"  ✗ Tool registry test failed: {e}")
        return False


def test_agent_initialization():
    """Test that the agent can be initialized."""
    console.print("\n[bold cyan]Testing Agent Initialization...[/bold cyan]")
    
    try:
        from agent_core import AgenticAI
        
        agent = AgenticAI()
        console.print("  ✓ Agent initialized successfully")
        
        # Test memory
        if agent.memory:
            console.print("  ✓ Memory system initialized")
        
        # Test tools
        if agent.tools:
            console.print(f"  ✓ Tools available: {len(agent.tools.tools)}")
        
        # Test planner
        if agent.planner:
            console.print("  ✓ Planner initialized")
        
        return True
    
    except Exception as e:
        console.print(f"  ✗ Agent initialization failed: {e}")
        return False


def test_simple_tool():
    """Test a simple tool execution."""
    console.print("\n[bold cyan]Testing Simple Tool Execution...[/bold cyan]")
    
    try:
        from tools import calculate_math
        
        result = calculate_math("2 + 2")
        
        if result.get("status") == "success" and result.get("result") == 4:
            console.print("  ✓ Calculate tool works correctly")
            console.print(f"    Result: {result}")
            return True
        else:
            console.print(f"  ✗ Calculate tool returned unexpected result: {result}")
            return False
    
    except Exception as e:
        console.print(f"  ✗ Tool execution failed: {e}")
        return False


def test_web_search():
    """Test web search tool (requires internet)."""
    console.print("\n[bold cyan]Testing Web Search (requires internet)...[/bold cyan]")
    
    try:
        from tools import web_search
        
        console.print("  Searching for 'Python programming'...")
        result = web_search("Python programming", num_results=2)
        
        if result.get("results"):
            console.print(f"  ✓ Web search returned {len(result['results'])} results")
            return True
        else:
            console.print("  ⚠ Web search returned no results (may be rate limited)")
            return True  # Don't fail on this
    
    except Exception as e:
        console.print(f"  ⚠ Web search test failed: {e} (may be network issue)")
        return True  # Don't fail on network issues


def run_all_tests():
    """Run all tests and report results."""
    console.print(Panel(
        "[bold]Agentic AI System Test Suite[/bold]\n\n"
        "This will verify that all components are working correctly.",
        title="🧪 Test Suite",
        border_style="cyan"
    ))
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Tool Registry", test_tool_registry),
        ("Agent Initialization", test_agent_initialization),
        ("Simple Tool", test_simple_tool),
        ("Web Search", test_web_search),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            console.print(f"\n[bold red]Unexpected error in {test_name}:[/bold red] {e}")
            results.append((test_name, False))
    
    # Summary
    console.print("\n" + "="*60)
    console.print("\n[bold cyan]Test Summary[/bold cyan]\n")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "[green]✓ PASSED[/green]" if result else "[red]✗ FAILED[/red]"
        console.print(f"  {test_name}: {status}")
    
    console.print(f"\n[bold]Results: {passed}/{total} tests passed[/bold]")
    
    if passed == total:
        console.print(Panel(
            "[bold green]All tests passed! ✓[/bold green]\n\n"
            "Your agentic AI system is ready to use.\n"
            "Run: python jarvis.py",
            title="✅ Success",
            border_style="green"
        ))
    else:
        console.print(Panel(
            "[bold yellow]Some tests failed[/bold yellow]\n\n"
            "Check the errors above and:\n"
            "1. Ensure all dependencies are installed (pip install -r requirements.txt)\n"
            "2. Configure your Gemini API key in .env\n"
            "3. Check your internet connection",
            title="⚠ Warning",
            border_style="yellow"
        ))
    
    return passed == total


if __name__ == "__main__":
    try:
        success = run_all_tests()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Tests interrupted by user[/yellow]")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n\n[bold red]Fatal error:[/bold red] {e}")
        sys.exit(1)
