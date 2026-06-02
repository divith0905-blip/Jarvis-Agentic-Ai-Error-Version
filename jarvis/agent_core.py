"""
agent_core.py — Agentic AI Core with autonomous reasoning, planning, and tool orchestration.

This module implements a full agentic AI system that can:
- Break down complex goals into actionable plans
- Use tools autonomously to gather information
- Reason about next steps and adapt strategies
- Maintain memory across interactions
- Learn from past actions
"""

import json
import time
from typing import Any, Dict, List, Optional, Callable
from dataclasses import dataclass, asdict
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.tree import Tree

import config
from google import genai
from google.genai import types

console = Console()


# ══════════════════════════════════════════════════════════════════════════════
# AGENT MEMORY & STATE
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class AgentMemory:
    """Persistent memory for the agent."""
    short_term: List[Dict[str, Any]]  # Recent interactions
    long_term: List[Dict[str, Any]]   # Important facts and learnings
    goals: List[str]                   # Current active goals
    completed_tasks: List[Dict[str, Any]]  # Task history
    knowledge_base: Dict[str, Any]     # Accumulated knowledge
    
    def add_short_term(self, entry: Dict[str, Any]):
        self.short_term.append(entry)
        if len(self.short_term) > 50:  # Keep last 50 entries
            self.short_term = self.short_term[-50:]
    
    def add_long_term(self, entry: Dict[str, Any]):
        """Store important information in long-term memory."""
        self.long_term.append({
            **entry,
            "timestamp": datetime.now().isoformat()
        })
    
    def add_knowledge(self, topic: str, info: Any):
        """Add to knowledge base."""
        self.knowledge_base[topic] = {
            "data": info,
            "updated": datetime.now().isoformat()
        }
    
    def get_context_summary(self) -> str:
        """Generate a summary of current context for the agent."""
        summary = []
        
        if self.goals:
            summary.append(f"Active Goals: {', '.join(self.goals)}")
        
        if self.short_term:
            recent = self.short_term[-5:]
            summary.append(f"Recent Context: {len(recent)} recent interactions")
        
        if self.knowledge_base:
            summary.append(f"Knowledge Base: {len(self.knowledge_base)} topics")
        
        return "\n".join(summary) if summary else "No active context"


# ══════════════════════════════════════════════════════════════════════════════
# AGENT TOOLS REGISTRY
# ══════════════════════════════════════════════════════════════════════════════

class ToolRegistry:
    """Registry of all tools available to the agent."""
    
    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}
        self._register_default_tools()
    
    def register(self, name: str, func: Callable, description: str, 
                 parameters: Dict[str, str], category: str = "general"):
        """Register a new tool."""
        self.tools[name] = {
            "function": func,
            "description": description,
            "parameters": parameters,
            "category": category
        }
    
    def _register_default_tools(self):
        """Register all default tools."""
        from tools import (
            web_search, web_scrape, wikipedia_search, news_search,
            arxiv_search, github_search, youtube_search, weather_api,
            calculate_math, python_execute, file_operations,
            system_command, database_query, api_request,
            image_analysis, text_analysis, translation,
            code_analysis, code_generation, data_visualization
        )
        
        # Web & Information Gathering
        self.register("web_search", web_search, 
                     "Search the web for current information",
                     {"query": "search query"}, "information")
        
        self.register("web_scrape", web_scrape,
                     "Extract content from a specific URL",
                     {"url": "target URL"}, "information")
        
        self.register("wikipedia", wikipedia_search,
                     "Search Wikipedia for encyclopedic knowledge",
                     {"query": "topic to search"}, "information")
        
        self.register("news_search", news_search,
                     "Search for latest news articles",
                     {"query": "news topic", "days": "days back (optional)"}, "information")
        
        self.register("arxiv_search", arxiv_search,
                     "Search academic papers on arXiv",
                     {"query": "research topic"}, "information")
        
        self.register("github_search", github_search,
                     "Search GitHub repositories and code",
                     {"query": "search query", "type": "repos/code/issues"}, "information")
        
        self.register("youtube_search", youtube_search,
                     "Search YouTube videos",
                     {"query": "search query"}, "information")
        
        self.register("weather", weather_api,
                     "Get current weather and forecast",
                     {"location": "city name"}, "information")
        
        # Computation & Execution
        self.register("calculate", calculate_math,
                     "Perform mathematical calculations",
                     {"expression": "math expression"}, "computation")
        
        self.register("python_exec", python_execute,
                     "Execute Python code safely",
                     {"code": "Python code to execute"}, "computation")
        
        self.register("system_cmd", system_command,
                     "Execute system commands",
                     {"command": "command to run"}, "system")
        
        # Data Operations
        self.register("file_ops", file_operations,
                     "Read, write, or manipulate files",
                     {"operation": "read/write/list", "path": "file path", "content": "content (for write)"}, "data")
        
        self.register("api_request", api_request,
                     "Make HTTP API requests",
                     {"url": "API endpoint", "method": "GET/POST/etc", "data": "request data"}, "data")
        
        # Analysis & Generation
        self.register("image_analysis", image_analysis,
                     "Analyze images using vision AI",
                     {"image_path": "path to image", "query": "what to analyze"}, "analysis")
        
        self.register("text_analysis", text_analysis,
                     "Analyze text for sentiment, entities, etc.",
                     {"text": "text to analyze", "analysis_type": "sentiment/entities/summary"}, "analysis")
        
        self.register("translate", translation,
                     "Translate text between languages",
                     {"text": "text to translate", "target_lang": "target language"}, "analysis")
        
        self.register("code_analysis", code_analysis,
                     "Analyze code for bugs, complexity, etc.",
                     {"code": "code to analyze", "language": "programming language"}, "analysis")
        
        self.register("code_gen", code_generation,
                     "Generate code from description",
                     {"description": "what to build", "language": "target language"}, "generation")
        
        self.register("visualize", data_visualization,
                     "Create data visualizations",
                     {"data": "data to visualize", "chart_type": "bar/line/pie/etc"}, "generation")
    
    def get_tool(self, name: str) -> Optional[Dict[str, Any]]:
        """Get a tool by name."""
        return self.tools.get(name)
    
    def list_tools(self, category: Optional[str] = None) -> List[str]:
        """List all available tools, optionally filtered by category."""
        if category:
            return [name for name, tool in self.tools.items() 
                   if tool["category"] == category]
        return list(self.tools.keys())
    
    def get_tools_description(self) -> str:
        """Get formatted description of all tools."""
        categories = {}
        for name, tool in self.tools.items():
            cat = tool["category"]
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(f"  • {name}: {tool['description']}")
        
        result = []
        for cat, tools in sorted(categories.items()):
            result.append(f"\n{cat.upper()}:")
            result.extend(tools)
        
        return "\n".join(result)


# ══════════════════════════════════════════════════════════════════════════════
# AGENTIC PLANNER
# ══════════════════════════════════════════════════════════════════════════════

@dataclass
class Task:
    """Represents a single task in a plan."""
    id: int
    description: str
    tool: Optional[str]
    parameters: Dict[str, Any]
    dependencies: List[int]
    status: str = "pending"  # pending, in_progress, completed, failed
    result: Any = None
    reasoning: str = ""


class AgentPlanner:
    """Plans and executes multi-step tasks autonomously."""
    
    def __init__(self, tool_registry: ToolRegistry, memory: AgentMemory):
        self.tools = tool_registry
        self.memory = memory
        self.client = self._init_client()
    
    def _init_client(self):
        """Initialize Gemini client."""
        key = config.GEMINI_API_KEY.strip()
        if not key or key == "your_gemini_api_key_here":
            return None
        try:
            return genai.Client(api_key=key)
        except Exception as e:
            console.print(f"[bold red]Gemini init error:[/bold red] {e}")
            return None
    
    def create_plan(self, goal: str) -> List[Task]:
        """Create a multi-step plan to achieve a goal."""
        if not self.client:
            console.print("[yellow]AI offline - cannot create plan[/yellow]")
            return []
        
        console.print(Panel(f"[bold cyan]Planning:[/bold cyan] {goal}", 
                           title="🧠 Agent Thinking", border_style="cyan"))
        
        # Get available tools
        tools_desc = self.tools.get_tools_description()
        context = self.memory.get_context_summary()
        
        planning_prompt = f"""You are an autonomous AI agent. Break down this goal into a detailed action plan.

GOAL: {goal}

AVAILABLE TOOLS:
{tools_desc}

CURRENT CONTEXT:
{context}

Create a step-by-step plan. For each step, specify:
1. What needs to be done
2. Which tool to use (or "reasoning" if no tool needed)
3. Parameters for the tool
4. Dependencies on previous steps (by step number)
5. Your reasoning for this step

Return ONLY a valid JSON array with no extra text. Format:
[
  {{
    "step": 1,
    "description": "Search for current information about X",
    "tool": "web_search",
    "parameters": {{"query": "X latest information"}},
    "dependencies": [],
    "reasoning": "Need current data before proceeding"
  }}
]

Be thorough but efficient. Use tools to gather real information from the world.
IMPORTANT: Return ONLY the JSON array, no markdown, no explanations.
"""
        
        # Try multiple models
        models_to_try = [
            "models/gemini-2.0-flash-exp",
            "models/gemini-1.5-flash",
            "models/gemini-1.5-pro"
        ]
        
        for model_name in models_to_try:
            try:
                response = self.client.models.generate_content(
                    model=model_name,
                    contents=planning_prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                        max_output_tokens=2000,
                    )
                )
                
                # Extract JSON from response
                text = response.text.strip()
                
                # Remove markdown code blocks if present
                if "```json" in text.lower():
                    parts = text.split("```")
                    for part in parts:
                        if part.strip().startswith("json"):
                            text = part[4:].strip()
                            break
                        elif part.strip().startswith("[") or part.strip().startswith("{"):
                            text = part.strip()
                            break
                elif "```" in text:
                    parts = text.split("```")
                    for part in parts:
                        if part.strip().startswith("[") or part.strip().startswith("{"):
                            text = part.strip()
                            break
                
                # Find JSON array in text
                if "[" in text and "]" in text:
                    start = text.find("[")
                    end = text.rfind("]") + 1
                    text = text[start:end]
                
                # Clean up common JSON issues
                text = text.replace("\n", " ")
                text = text.replace("\r", "")
                
                # Try to parse JSON
                try:
                    plan_data = json.loads(text)
                except json.JSONDecodeError as je:
                    console.print(f"[yellow]JSON parse error, trying to fix...[/yellow]")
                    # Try to fix common issues
                    text = text.replace("'", '"')  # Replace single quotes
                    text = text.replace(",]", "]")  # Remove trailing commas
                    text = text.replace(",}", "}")
                    plan_data = json.loads(text)
                
                # Validate plan_data is a list
                if not isinstance(plan_data, list):
                    console.print("[yellow]AI returned invalid plan format, creating simple plan...[/yellow]")
                    plan_data = [{
                        "step": 1,
                        "description": goal,
                        "tool": "reasoning",
                        "parameters": {},
                        "dependencies": [],
                        "reasoning": "Fallback to simple reasoning"
                    }]
                
                # Convert to Task objects
                tasks = []
                for item in plan_data:
                    task = Task(
                        id=item.get("step", len(tasks) + 1),
                        description=item.get("description", "Unknown task"),
                        tool=item.get("tool", "reasoning"),
                        parameters=item.get("parameters", {}),
                        dependencies=item.get("dependencies", []),
                        reasoning=item.get("reasoning", "")
                    )
                    tasks.append(task)
                
                # Display plan
                if tasks:
                    self._display_plan(tasks)
                return tasks
                
            except json.JSONDecodeError as je:
                console.print(f"[yellow]Model {model_name} returned invalid JSON, trying next model...[/yellow]")
                continue
            except Exception as e:
                err_str = str(e)
                if "NOT_FOUND" in err_str or "not found" in err_str.lower():
                    continue
                console.print(f"[yellow]Model {model_name} failed: {e}, trying next...[/yellow]")
                continue
        
        # If all models failed, return a simple fallback plan
        console.print("[yellow]All models failed, using fallback plan[/yellow]")
        return [Task(
            id=1,
            description=goal,
            tool="reasoning",
            parameters={},
            dependencies=[],
            reasoning="Fallback plan - will use standard AI response"
        )]
    
    def _display_plan(self, tasks: List[Task]):
        """Display the plan in a nice tree format."""
        tree = Tree("📋 [bold]Execution Plan[/bold]")
        
        for task in tasks:
            deps = f" (depends on: {', '.join(map(str, task.dependencies))})" if task.dependencies else ""
            tool_info = f" → [cyan]{task.tool}[/cyan]" if task.tool else ""
            node = tree.add(f"[bold]{task.id}.[/bold] {task.description}{tool_info}{deps}")
            if task.reasoning:
                node.add(f"[dim]💭 {task.reasoning}[/dim]")
        
        console.print(tree)
    
    def execute_plan(self, tasks: List[Task]) -> Dict[str, Any]:
        """Execute a plan step by step."""
        results = {}
        
        for task in tasks:
            # Check dependencies
            if not self._dependencies_met(task, results):
                console.print(f"[yellow]⏸ Step {task.id}: Waiting for dependencies[/yellow]")
                continue
            
            console.print(f"\n[bold green]▶ Step {task.id}:[/bold green] {task.description}")
            task.status = "in_progress"
            
            try:
                if task.tool == "reasoning" or task.tool is None:
                    # Pure reasoning step
                    result = self._reason_about(task, results)
                else:
                    # Execute tool
                    result = self._execute_tool(task, results)
                
                task.status = "completed"
                task.result = result
                results[task.id] = result
                
                # Store in memory
                self.memory.add_short_term({
                    "type": "task_completion",
                    "task": task.description,
                    "result": str(result)[:200],  # Truncate long results
                    "timestamp": datetime.now().isoformat()
                })
                
                console.print(f"[green]✓ Completed[/green]")
                
            except Exception as e:
                task.status = "failed"
                console.print(f"[bold red]✗ Failed:[/bold red] {e}")
                results[task.id] = {"error": str(e)}
        
        return results
    
    def _dependencies_met(self, task: Task, results: Dict[int, Any]) -> bool:
        """Check if all dependencies are completed."""
        for dep_id in task.dependencies:
            if dep_id not in results or isinstance(results[dep_id], dict) and "error" in results[dep_id]:
                return False
        return True
    
    def _execute_tool(self, task: Task, previous_results: Dict[int, Any]) -> Any:
        """Execute a tool with given parameters."""
        tool_info = self.tools.get_tool(task.tool)
        if not tool_info:
            raise ValueError(f"Tool '{task.tool}' not found")
        
        # Resolve parameter references to previous results
        params = self._resolve_parameters(task.parameters, previous_results)
        
        console.print(f"[dim]  Tool: {task.tool}[/dim]")
        console.print(f"[dim]  Params: {params}[/dim]")
        
        # Execute the tool
        func = tool_info["function"]
        result = func(**params)
        
        return result
    
    def _resolve_parameters(self, params: Dict[str, Any], 
                           previous_results: Dict[int, Any]) -> Dict[str, Any]:
        """Resolve parameter references like $step_1 to actual values."""
        resolved = {}
        for key, value in params.items():
            if isinstance(value, str) and value.startswith("$step_"):
                step_id = int(value.split("_")[1])
                resolved[key] = previous_results.get(step_id, value)
            else:
                resolved[key] = value
        return resolved
    
    def _reason_about(self, task: Task, previous_results: Dict[int, Any]) -> str:
        """Use AI to reason about information."""
        if not self.client:
            return "AI offline - cannot reason"
        
        context = "\n".join([
            f"Step {step_id}: {str(result)[:500]}" 
            for step_id, result in previous_results.items()
        ])
        
        prompt = f"""Based on the following information, {task.description}

PREVIOUS RESULTS:
{context}

Provide a clear, concise answer."""
        
        # Try multiple models
        models_to_try = [
            "models/gemini-2.0-flash-exp",
            "models/gemini-1.5-flash",
            "models/gemini-1.5-pro"
        ]
        
        for model_name in models_to_try:
            try:
                response = self.client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(temperature=0.7, max_output_tokens=500)
                )
                return response.text.strip()
            except Exception as e:
                err_str = str(e)
                if "NOT_FOUND" in err_str or "not found" in err_str.lower():
                    continue
                console.print(f"[dim yellow]Model {model_name} failed, trying next...[/dim yellow]")
                continue
        
        return f"Reasoning failed: All models unavailable. Context: {context[:200]}"


# ══════════════════════════════════════════════════════════════════════════════
# MAIN AGENT CLASS
# ══════════════════════════════════════════════════════════════════════════════

class AgenticAI:
    """Main agentic AI system with autonomous capabilities."""
    
    def __init__(self):
        self.memory = AgentMemory(
            short_term=[],
            long_term=[],
            goals=[],
            completed_tasks=[],
            knowledge_base={}
        )
        self.tools = ToolRegistry()
        self.planner = AgentPlanner(self.tools, self.memory)
        
        console.print(Panel(
            "[bold green]🤖 Agentic AI System Initialized[/bold green]\n\n"
            f"• {len(self.tools.tools)} tools available\n"
            "• Autonomous planning enabled\n"
            "• World knowledge gathering active\n"
            "• Multi-step reasoning ready\n\n"
            "[dim]💡 Try: 'research the latest AI breakthroughs'[/dim]\n"
            "[dim]📖 Docs: AGENTIC_AI_GUIDE.md | START_HERE.md[/dim]",
            title="🌍 World Knowledge Access Enabled",
            border_style="green"
        ))
    
    def process(self, user_input: str) -> str:
        """Process user input with full agentic capabilities."""
        
        # Add to memory
        self.memory.add_short_term({
            "type": "user_input",
            "content": user_input,
            "timestamp": datetime.now().isoformat()
        })
        
        # Determine if this needs planning or direct response
        if self._needs_planning(user_input):
            return self._handle_complex_goal(user_input)
        else:
            return self._handle_simple_query(user_input)
    
    def _needs_planning(self, input_text: str) -> bool:
        """Determine if input requires multi-step planning."""
        planning_keywords = [
            "research", "find out", "learn about", "investigate",
            "compare", "analyze", "create", "build", "develop",
            "gather information", "collect data", "comprehensive",
            "detailed", "thorough", "all about", "everything about"
        ]
        
        text_lower = input_text.lower()
        return any(keyword in text_lower for keyword in planning_keywords)
    
    def _handle_complex_goal(self, goal: str) -> str:
        """Handle complex goals that require planning and execution."""
        
        # Add to active goals
        self.memory.goals.append(goal)
        
        # Create plan
        tasks = self.planner.create_plan(goal)
        
        if not tasks:
            return "I couldn't create a plan for that goal. Please try rephrasing."
        
        # Execute plan
        console.print("\n[bold cyan]🚀 Executing Plan...[/bold cyan]\n")
        results = self.planner.execute_plan(tasks)
        
        # Synthesize final answer
        final_answer = self._synthesize_results(goal, tasks, results)
        
        # Store completed task
        self.memory.completed_tasks.append({
            "goal": goal,
            "tasks": [asdict(t) for t in tasks],
            "results": results,
            "timestamp": datetime.now().isoformat()
        })
        
        # Remove from active goals
        if goal in self.memory.goals:
            self.memory.goals.remove(goal)
        
        return final_answer
    
    def _handle_simple_query(self, query: str) -> str:
        """Handle simple queries that don't need planning."""
        # Use existing brain.py for simple conversations
        import brain
        return brain.think(query)
    
    def _synthesize_results(self, goal: str, tasks: List[Task], 
                           results: Dict[int, Any]) -> str:
        """Synthesize all results into a coherent final answer."""
        
        if not self.planner.client:
            return "Task completed, but AI offline for synthesis."
        
        # Compile all results
        results_text = []
        for task in tasks:
            if task.id in results:
                result = results[task.id]
                if isinstance(result, dict) and "error" in result:
                    results_text.append(f"Step {task.id} ({task.description}): Failed - {result['error']}")
                else:
                    results_text.append(f"Step {task.id} ({task.description}): {str(result)[:500]}")
        
        synthesis_prompt = f"""You are an AI agent that has just completed a multi-step task.

ORIGINAL GOAL: {goal}

RESULTS FROM EACH STEP:
{chr(10).join(results_text)}

Synthesize these results into a comprehensive, well-organized answer to the original goal.
Be thorough but concise. Organize information logically. Cite specific findings.
"""
        
        # Try multiple models
        models_to_try = [
            "models/gemini-2.0-flash-exp",
            "models/gemini-1.5-flash",
            "models/gemini-1.5-pro"
        ]
        
        for model_name in models_to_try:
            try:
                response = self.planner.client.models.generate_content(
                    model=model_name,
                    contents=synthesis_prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                        max_output_tokens=1500
                    )
                )
                
                final_answer = response.text.strip()
                
                console.print(Panel(
                    final_answer,
                    title="📊 Final Synthesis",
                    border_style="green"
                ))
                
                return final_answer
                
            except Exception as e:
                err_str = str(e)
                if "NOT_FOUND" in err_str or "not found" in err_str.lower():
                    continue
                console.print(f"[dim yellow]Synthesis with {model_name} failed, trying next...[/dim yellow]")
                continue
        
        # If all models failed, return raw results
        console.print(f"[yellow]Synthesis failed with all models, returning raw results[/yellow]")
        return "\n\n".join(results_text)
    
    def get_status(self) -> str:
        """Get current agent status."""
        status = []
        status.append(f"Active Goals: {len(self.memory.goals)}")
        status.append(f"Completed Tasks: {len(self.memory.completed_tasks)}")
        status.append(f"Knowledge Base: {len(self.memory.knowledge_base)} topics")
        status.append(f"Available Tools: {len(self.tools.tools)}")
        return "\n".join(status)


# ══════════════════════════════════════════════════════════════════════════════
# GLOBAL INSTANCE
# ══════════════════════════════════════════════════════════════════════════════

_agent_instance: Optional[AgenticAI] = None

def get_agent() -> AgenticAI:
    """Get or create the global agent instance."""
    global _agent_instance
    if _agent_instance is None:
        _agent_instance = AgenticAI()
    return _agent_instance
