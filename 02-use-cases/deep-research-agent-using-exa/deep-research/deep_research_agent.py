#!/usr/bin/env python3
"""
Deep Research Agent - A comprehensive AI-powered research assistant

Built with Strands Agents and Exa for multi-step, thorough research investigations.
"""

import os
import sys
import time
from typing import Optional, List, Dict, Any
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set up bypass consent for smoother development experience
os.environ["BYPASS_TOOL_CONSENT"] = os.getenv("BYPASS_TOOL_CONSENT", "true")
os.environ["STRANDS_TOOL_CONSOLE_MODE"] = os.getenv("STRANDS_TOOL_CONSOLE_MODE", "enabled")

try:
    from exa_py import Exa
    from rich.console import Console
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich.markdown import Markdown
    import openai
    import boto3
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please install required packages: pip install exa_py openai rich boto3")
    sys.exit(1)


class DeepResearchAgent:
    """
    A comprehensive research agent that performs multi-step investigations
    using Exa's neural search and OpenAI's analysis capabilities.
    """
    
    def __init__(self, 
                 exa_api_key: str = None,
                 openai_api_key: str = None,
                 max_sources: int = None,
                 max_follow_ups: int = None):
        """
        Initialize the Deep Research Agent.
        
        Args:
            exa_api_key: Exa API key (default: from env)
            openai_api_key: OpenAI API key (default: from env)
            max_sources: Maximum sources per search (default: 8)
            max_follow_ups: Maximum follow-up searches (default: 2)
        """
        self.console = Console()
        
        # Configuration
        self.exa_api_key = exa_api_key or os.getenv("EXA_API_KEY")
        self.openai_api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        self.max_sources = max_sources or int(os.getenv("RESEARCH_MAX_SOURCES", "10"))
        self.max_follow_ups = max_follow_ups or int(os.getenv("RESEARCH_MAX_FOLLOW_UPS", "10"))
        
        # Ensure minimum sources and steps for truly deep research
        if self.max_sources < 10:
            self.console.print("⚠️ Minimum 10 sources required for deep research, adjusting...")
            self.max_sources = 10
        
        if self.max_follow_ups < 3:
            self.console.print("⚠️ Minimum 3 follow-up steps required for deep research, adjusting...")
            self.max_follow_ups = 3
        elif self.max_follow_ups > 50:
            self.console.print("⚠️ Maximum 50 follow-up steps allowed, adjusting...")
            self.max_follow_ups = 50
        
        # Validate maximum sources limit
        if self.max_sources > 100:
            self.console.print("⚠️ Maximum 100 sources per search allowed, adjusting...")
            self.max_sources = 100
        
        # Validate API keys
        if not self.exa_api_key:
            raise ValueError("EXA_API_KEY is required")
        if not self.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required")
        
        # Initialize components
        self.research_session = {
            "start_time": None,
            "queries_made": 0,
            "sources_analyzed": 0,
            "research_steps": []
        }
        
        self._initialize_tools()
    
    def _initialize_tools(self):
        """Initialize the research tools (Exa and OpenAI)."""
        try:
            # Initialize Exa client
            self.exa = Exa(api_key=self.exa_api_key)
            
            # Initialize OpenAI client
            self.openai_client = openai.OpenAI(api_key=self.openai_api_key)
            
            self.console.print("✅ Deep Research Agent initialized successfully!")
            self.console.print(f"   🔍 Exa API: Ready")
            self.console.print(f"   🧠 OpenAI API: Ready")
            self.console.print(f"   📊 Max sources: {self.max_sources}")
            self.console.print(f"   🔄 Max follow-ups: {self.max_follow_ups}")
            
        except Exception as e:
            self.console.print(f"❌ Failed to initialize tools: {e}")
            raise
    

    def exa_search_tool(self, query: str, num_results: int = None) -> dict:
        """
        Exa search tool - mimics strands tool interface.
        
        Args:
            query: Search query
            num_results: Number of results (default: max_sources)
            
        Returns:
            Search results with metadata
        """
        num_results = num_results or self.max_sources
        
        try:
            self.console.print(f"🔍 Searching: '{query}' ({num_results} sources)")
            
            # Use search_and_contents for comprehensive results
            results = self.exa.search_and_contents(
                query=query,
                num_results=num_results,
                text=True
            )
            
            # Format results in a structured way
            formatted_results = []
            for i, result in enumerate(results.results, 1):
                formatted_results.append({
                    'index': i,
                    'title': result.title,
                    'url': result.url,
                    'content': result.text[:2000] if result.text else "No content available",
                    'full_content': result.text or ""
                })
            
            self.console.print(f"✅ Found {len(formatted_results)} sources")
            self.research_session["sources_analyzed"] += len(formatted_results)
            
            return {
                'query': query,
                'results': formatted_results,
                'total_found': len(formatted_results)
            }
            
        except Exception as e:
            self.console.print(f"❌ Search failed: {e}")
            return {'query': query, 'results': [], 'error': str(e)}
    
    def analyze_sources_tool(self, search_data: dict, focus_areas: list = None) -> str:
        """
        Analyze search results using OpenAI - mimics strands tool interface.
        
        Args:
            search_data: Results from exa_search_tool
            focus_areas: Specific areas to focus analysis on
            
        Returns:
            Comprehensive analysis report
        """
        if not search_data.get('results'):
            return "No sources found to analyze."
        
        try:
            self.console.print("🧠 Analyzing sources with AI...")
            
            # Prepare sources for analysis
            sources_text = ""
            for source in search_data['results']:
                sources_text += f"\n\n**Source {source['index']}: {source['title']}**\n"
                sources_text += f"URL: {source['url']}\n"
                sources_text += f"Content: {source['content'][:1500]}...\n"
                sources_text += "-" * 50
            
            # Create focused prompt
            focus_instruction = ""
            if focus_areas:
                focus_instruction = f"\n\nPlease pay special attention to these areas: {', '.join(focus_areas)}"
            
            prompt = f"""You are an expert research analyst. Please analyze the following sources about "{search_data['query']}" and provide a comprehensive research report.{focus_instruction}

SOURCES:
{sources_text}

Please provide a structured analysis with:

## Executive Summary
Brief overview of key findings (2-3 sentences)

## Key Findings
- Main insights from the research
- Important trends or patterns  
- Significant data points or statistics

## Detailed Analysis
Comprehensive breakdown of the topic based on the sources, including:
- Current state and developments
- Expert opinions and perspectives
- Challenges and opportunities
- Future outlook

## Source Summary
Brief description of each source and its contribution:
{chr(10).join([f"- **{s['title']}**: Key contribution from this source" for s in search_data['results']])}

## Areas for Further Research
Suggested topics for additional investigation

Please be thorough, accurate, and cite specific information from the sources."""

            # Call OpenAI API
            response = self.openai_client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are an expert research analyst who provides comprehensive, well-structured research reports based on provided sources."},
                    {"role": "user", "content": prompt}
                ],
            )
            
            analysis = response.choices[0].message.content
            self.console.print("✅ Analysis completed!")
            
            return analysis
            
        except Exception as e:
            self.console.print(f"❌ Analysis failed: {e}")
            return f"Analysis failed: {str(e)}"
    
    def identify_follow_up_queries(self, initial_analysis: str, original_query: str) -> List[str]:
        """
        Use AI to identify follow-up research queries based on initial analysis.
        
        Args:
            initial_analysis: The initial research analysis
            original_query: The original research query
            
        Returns:
            List of follow-up queries for deeper research
        """
        try:
            self.console.print("🧠 Identifying areas for deeper research...")
            
            prompt = f"""Based on the following research analysis about "{original_query}", identify 3-5 specific follow-up research queries that would provide deeper insights.

INITIAL ANALYSIS:
{initial_analysis[:2000]}...

Please suggest specific, focused follow-up queries that would:
1. Investigate gaps or limitations mentioned in the analysis
2. Explore specific applications or case studies
3. Examine different perspectives or approaches
4. Look into recent developments or future trends
5. Analyze challenges and solutions in more detail

Return ONLY a numbered list of specific, searchable queries (no explanations):
1. [specific query]
2. [specific query]
3. [specific query]
etc."""

            response = self.openai_client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are a research strategist who identifies specific follow-up research questions to deepen understanding of a topic."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.4
            )
            
            follow_up_text = response.choices[0].message.content
            
            # Extract queries from numbered list
            follow_up_queries = []
            for line in follow_up_text.split('\n'):
                line = line.strip()
                if line and (line[0].isdigit() or line.startswith('-')):
                    # Remove number/bullet and clean up
                    query = line.split('.', 1)[-1].strip() if '.' in line else line[1:].strip()
                    if query and len(query) > 10:  # Ensure meaningful queries
                        follow_up_queries.append(query)
            
            self.console.print(f"✅ Identified {len(follow_up_queries)} follow-up research areas")
            return follow_up_queries[:self.max_follow_ups]
            
        except Exception as e:
            self.console.print(f"❌ Follow-up identification failed: {e}")
            return []
    
    def deep_research(self, query: str, interactive: bool = True) -> str:
        """
        Conduct truly deep, multi-step research with follow-up investigations.
        
        Args:
            query: The research question or topic
            interactive: Whether to show progress updates
            
        Returns:
            Comprehensive multi-step research report
        """
        self.research_session = {
            "start_time": datetime.now(),
            "queries_made": 0,
            "sources_analyzed": 0,
            "research_steps": [],
            "original_query": query,
            "follow_up_analyses": []
        }
        
        if interactive:
            self.console.print(Panel(
                f"[bold cyan]🔬 Starting DEEP Multi-Step Research[/bold cyan]\n\n"
                f"[bold]Topic:[/bold] {query}\n"
                f"[bold]Initial Sources:[/bold] {self.max_sources}\n"
                f"[bold]Follow-up Steps:[/bold] Up to {self.max_follow_ups}\n"
                f"[bold]Timestamp:[/bold] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
                f"[dim]This will be a comprehensive, multi-step investigation...[/dim]",
                title="Deep Research Session",
                border_style="blue"
            ))
        
        all_analyses = []
        all_sources_data = []
        
        try:
            if interactive:
                with Progress(
                    SpinnerColumn(),
                    TextColumn("[progress.description]{task.description}"),
                    console=self.console
                ) as progress:
                    
                    # Step 1: Initial comprehensive search
                    search_task = progress.add_task("🔍 Initial deep search...", total=None)
                    initial_search_data = self.exa_search_tool(query, self.max_sources)
                    progress.update(search_task, description="✅ Initial sources found!")
                    
                    if initial_search_data.get('error'):
                        return f"Research failed: {initial_search_data['error']}"
                    
                    all_sources_data.append(initial_search_data)
                    
                    # Step 2: Analyze initial results
                    analysis_task = progress.add_task("🧠 Analyzing initial findings...", total=None)
                    initial_analysis = self.analyze_sources_tool(initial_search_data)
                    progress.update(analysis_task, description="✅ Initial analysis complete!")
                    
                    all_analyses.append({"step": "initial", "query": query, "analysis": initial_analysis})
                    
                    # Step 3: Identify follow-up research areas
                    followup_task = progress.add_task("🎯 Planning follow-up research...", total=None)
                    follow_up_queries = self.identify_follow_up_queries(initial_analysis, query)
                    progress.update(followup_task, description=f"✅ {len(follow_up_queries)} follow-up areas identified!")
                    
                    # Step 4: Conduct follow-up research
                    for i, follow_up_query in enumerate(follow_up_queries, 1):
                        step_task = progress.add_task(f"🔍 Follow-up {i}/{len(follow_up_queries)}: {follow_up_query[:50]}...", total=None)
                        
                        # Search for follow-up
                        follow_up_search = self.exa_search_tool(follow_up_query, self.max_sources)  # Same sources as initial
                        if not follow_up_search.get('error'):
                            all_sources_data.append(follow_up_search)
                            
                            # Analyze follow-up
                            follow_up_analysis = self.analyze_sources_tool(follow_up_search, focus_areas=[follow_up_query])
                            all_analyses.append({"step": f"follow_up_{i}", "query": follow_up_query, "analysis": follow_up_analysis})
                            
                            progress.update(step_task, description=f"✅ Follow-up {i} completed!")
                        else:
                            progress.update(step_task, description=f"⚠️ Follow-up {i} failed")
                    
                    # Step 5: Synthesize all findings
                    synthesis_task = progress.add_task("🧩 Synthesizing comprehensive report...", total=None)
                    final_report = self.synthesize_deep_research(all_analyses, query)
                    progress.update(synthesis_task, description="✅ Deep research complete!")
                    
            else:
                # Non-interactive mode - same logic without progress bars
                initial_search_data = self.exa_search_tool(query, self.max_sources)
                if initial_search_data.get('error'):
                    return f"Research failed: {initial_search_data['error']}"
                
                initial_analysis = self.analyze_sources_tool(initial_search_data)
                all_analyses.append({"step": "initial", "query": query, "analysis": initial_analysis})
                
                follow_up_queries = self.identify_follow_up_queries(initial_analysis, query)
                
                for i, follow_up_query in enumerate(follow_up_queries, 1):
                    follow_up_search = self.exa_search_tool(follow_up_query, self.max_sources)
                    if not follow_up_search.get('error'):
                        follow_up_analysis = self.analyze_sources_tool(follow_up_search, focus_areas=[follow_up_query])
                        all_analyses.append({"step": f"follow_up_{i}", "query": follow_up_query, "analysis": follow_up_analysis})
                
                final_report = self.synthesize_deep_research(all_analyses, query)
            
            # Update session stats
            self.research_session["end_time"] = datetime.now()
            self.research_session["duration"] = (
                self.research_session["end_time"] - self.research_session["start_time"]
            ).total_seconds()
            self.research_session["queries_made"] = len(all_analyses)
            self.research_session["research_steps"] = [a["query"] for a in all_analyses]
            
            if interactive:
                self._display_deep_research_summary()
            
            return final_report
            
        except Exception as e:
            self.console.print(f"❌ Deep research failed: {e}")
            return f"Deep research failed: {str(e)}"
    
    def research(self, query: str, interactive: bool = True) -> str:
        """
        Main research method - delegates to deep_research for comprehensive investigation.
        """
        return self.deep_research(query, interactive)
    
    def synthesize_deep_research(self, all_analyses: List[Dict], original_query: str) -> str:
        """
        Synthesize all research findings into a comprehensive final report.
        
        Args:
            all_analyses: List of all analysis results from initial + follow-ups
            original_query: The original research query
            
        Returns:
            Comprehensive synthesized research report
        """
        try:
            self.console.print("🧩 Synthesizing comprehensive research report...")
            
            # Prepare all findings for synthesis
            findings_text = f"ORIGINAL RESEARCH QUERY: {original_query}\n\n"
            
            for i, analysis_data in enumerate(all_analyses):
                step = analysis_data["step"]
                query = analysis_data["query"]
                analysis = analysis_data["analysis"]
                
                findings_text += f"=== RESEARCH STEP {i+1}: {step.upper()} ===\n"
                findings_text += f"Query: {query}\n"
                findings_text += f"Analysis: {analysis[:1500]}...\n\n"
            
            synthesis_prompt = f"""You are a senior research analyst tasked with synthesizing multiple research investigations into a comprehensive final report.

RESEARCH FINDINGS TO SYNTHESIZE:
{findings_text}

Please create a comprehensive final report that:

## 🎯 DEEP RESEARCH SYNTHESIS: {original_query}

### Executive Summary
Provide a comprehensive 3-4 sentence summary that captures the essence of ALL research steps.

### Comprehensive Findings
Synthesize insights from all research steps into major themes and discoveries:
- Primary insights from initial research
- Additional insights from follow-up investigations
- Connections and patterns across all research steps
- Contradictions or gaps identified

### Multi-Perspective Analysis
Detailed analysis that incorporates findings from all research steps:
- Current state and recent developments
- Multiple expert perspectives and approaches
- Challenges and opportunities identified across all investigations
- Future outlook based on comprehensive findings

### Research Journey Summary
Brief overview of the research process:
- Initial investigation focus and findings
- Follow-up areas explored and why
- Key insights gained from multi-step approach

### Consolidated Sources & Evidence
Most important sources and evidence from across all research steps.

### Strategic Recommendations
Based on the comprehensive multi-step investigation, provide actionable recommendations.

### Areas for Continued Deep Research
Suggest specific areas for even deeper investigation based on all findings.

Please ensure the final report reflects the depth and breadth of the multi-step research process."""

            response = self.openai_client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are a senior research analyst who synthesizes multiple research investigations into comprehensive final reports."},
                    {"role": "user", "content": synthesis_prompt}
                ],
                max_tokens=3000,
                temperature=0.3
            )
            
            final_report = response.choices[0].message.content
            self.console.print("✅ Deep research synthesis completed!")
            
            return final_report
            
        except Exception as e:
            self.console.print(f"❌ Synthesis failed: {e}")
            # Fallback: return the initial analysis if synthesis fails
            return all_analyses[0]["analysis"] if all_analyses else f"Synthesis failed: {str(e)}"
    
    def _display_deep_research_summary(self):
        """Display a summary of the deep research session."""
        duration = self.research_session.get("duration", 0)
        queries_made = self.research_session.get("queries_made", 0)
        sources_analyzed = self.research_session.get("sources_analyzed", 0)
        research_steps = self.research_session.get("research_steps", [])
        
        summary = f"""[bold green]🎯 DEEP Research Session Complete![/bold green]

⏱️  **Total Duration:** {duration:.1f} seconds
📊 **Original Topic:** {self.research_session.get('original_query', 'Unknown')}
🔍 **Research Steps:** {queries_made} (initial + follow-ups)
📄 **Total Sources:** {sources_analyzed}
🧠 **AI Model:** OpenAI GPT-4o

[bold cyan]Research Journey:[/bold cyan]
{chr(10).join([f"  {i+1}. {step}" for i, step in enumerate(research_steps)])}

[dim]Session ID: {id(self.research_session)}[/dim]"""
        
        self.console.print(Panel(summary, title="Deep Research Summary", border_style="green"))
    
    def _display_session_summary(self):
        """Display a summary of the research session."""
        duration = self.research_session.get("duration", 0)
        
        summary = f"""[bold green]Research Session Complete![/bold green]

⏱️  **Duration:** {duration:.1f} seconds
📊 **Topic:** {self.research_session.get('original_query', 'Unknown')}
🔍 **Sources Analyzed:** {self.research_session.get('sources_analyzed', 0)}
🧠 **AI Model:** OpenAI GPT-4o

[dim]Session ID: {id(self.research_session)}[/dim]"""
        
        self.console.print(Panel(summary, title="Session Summary", border_style="green"))
    
    def interactive_mode(self):
        """Run the agent in interactive mode for multiple research queries."""
        self.console.print(Panel(
            "[bold cyan]🔬 Deep Research Agent[/bold cyan]\n\n"
            "[bold]Ready to conduct comprehensive research![/bold]\n\n"
            "✨ I can help you with:\n"
            "   📚 Academic and technical research\n"
            "   📊 Market and industry analysis\n"
            "   🔍 Current events and trends\n"
            "   🧬 Scientific developments\n"
            "   💡 Technology innovations\n\n"
            "[bold green]Examples:[/bold green]\n"
            "   • 'Research quantum computing applications in healthcare'\n"
            "   • 'Analyze current AI safety regulations globally'\n"
            "   • 'Investigate sustainable energy trends in 2024'\n\n"
            "🚪 Type 'exit' to quit",
            title="Welcome",
            border_style="blue"
        ))
        
        while True:
            try:
                query = input("\n🤔 Research Query: ").strip()
                
                if not query:
                    self.console.print("💭 Please enter a research query or 'exit' to quit")
                    continue
                
                if query.lower() in ["exit", "quit", "bye", "goodbye"]:
                    self.console.print(Panel(
                        "[bold green]👋 Thank you for using Deep Research Agent![/bold green]\n"
                        "🎉 Happy researching!",
                        title="Goodbye",
                        border_style="green"
                    ))
                    break
                
                # Conduct research
                self.console.print()  # Add space
                result = self.research(query, interactive=True)
                
                # Display result
                self.console.print("\n" + "="*80)
                self.console.print(Markdown("# 📋 Research Report"))
                self.console.print("="*80)
                self.console.print(Markdown(result))
                self.console.print("="*80)
                
            except KeyboardInterrupt:
                self.console.print("\n\n🛑 Research interrupted by user")
                break
            except Exception as e:
                self.console.print(f"❌ An error occurred: {str(e)}")
                self.console.print("💡 Please try again or type 'exit' to quit")


def main():
    """Main entry point for the Deep Research Agent."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Deep Research Agent - Comprehensive AI-powered research assistant",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python deep_research_agent.py
  python deep_research_agent.py --query "quantum computing applications"
  python deep_research_agent.py --region us-west-2 --model anthropic.claude-3-haiku-20240307-v1:0
        """
    )
    
    parser.add_argument(
        "--query", "-q",
        help="Research query to investigate (if not provided, enters interactive mode)"
    )
    parser.add_argument(
        "--max-sources",
        type=int,
        default=int(os.getenv("RESEARCH_MAX_SOURCES", "10")),
        help="Maximum sources per search (default: 10, minimum: 10, max: 100)"
    )
    parser.add_argument(
        "--max-follow-ups",
        type=int,
        default=int(os.getenv("RESEARCH_MAX_FOLLOW_UPS", "10")),
        help="Maximum follow-up searches (default: 10, minimum: 3, max: 50)"
    )
    parser.add_argument(
        "--no-interactive",
        action="store_true",
        help="Disable interactive progress display"
    )
    
    args = parser.parse_args()
    
    # Validate API keys
    if not os.getenv("EXA_API_KEY"):
        print("❌ EXA_API_KEY environment variable is required")
        print("Get your API key at: https://dashboard.exa.ai/api-keys")
        sys.exit(1)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY environment variable is required")
        sys.exit(1)
    
    try:
        # Initialize the research agent
        agent = DeepResearchAgent(
            max_sources=args.max_sources,
            max_follow_ups=args.max_follow_ups
        )
        
        if args.query:
            # Single query mode
            result = agent.research(args.query, interactive=not args.no_interactive)
            print("\n" + "="*80)
            print("📋 RESEARCH REPORT")
            print("="*80)
            print(result)
            print("="*80)
        else:
            # Interactive mode
            agent.interactive_mode()
            
    except KeyboardInterrupt:
        print("\n👋 Research session interrupted. Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
