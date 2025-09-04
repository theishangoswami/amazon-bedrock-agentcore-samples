#!/usr/bin/env python3
"""
Example Research Queries for the Deep Research Agent

This script demonstrates various types of research queries and their expected outcomes.
"""

import os
import sys
from typing import Dict, List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from deep_research_agent import DeepResearchAgent
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.prompt import Prompt
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please install required packages: pip install -r requirements.txt")
    sys.exit(1)


# Example research queries organized by category
EXAMPLE_QUERIES = {
    "🔬 Technology & Science": [
        "Latest breakthroughs in quantum computing applications for drug discovery",
        "Current state of artificial intelligence safety research and regulations",
        "Recent advances in fusion energy technology and commercial viability",
        "Developments in brain-computer interface technology in 2024",
        "Progress in autonomous vehicle technology and regulatory challenges"
    ],
    
    "💰 Business & Economics": [
        "Impact of remote work on commercial real estate markets globally",
        "Sustainable investing trends and ESG criteria evolution in 2024",
        "Supply chain innovations and resilience strategies post-pandemic",
        "Cryptocurrency regulation developments across major economies",
        "Small business adaptation strategies in the digital economy"
    ],
    
    "🏥 Healthcare & Life Sciences": [
        "Recent advances in cancer immunotherapy and personalized medicine",
        "Mental health technology solutions and their effectiveness",
        "Gene therapy developments for rare diseases in 2024",
        "AI applications in medical diagnosis and their accuracy rates",
        "Telemedicine adoption trends and patient outcomes"
    ],
    
    "🌍 Environment & Sustainability": [
        "Climate change adaptation strategies for coastal cities",
        "Renewable energy storage solutions and grid integration challenges",
        "Carbon capture technology developments and scalability",
        "Sustainable agriculture practices and food security implications",
        "Circular economy implementation in manufacturing industries"
    ],
    
    "🏛️ Society & Policy": [
        "AI regulation frameworks being developed globally",
        "Social media impact on democratic processes and misinformation",
        "Future of work and automation's effect on employment",
        "Digital privacy regulations and their business implications",
        "Educational technology adoption in post-pandemic learning"
    ],
    
    "🎯 Industry-Specific": [
        "Fintech innovations in emerging markets and financial inclusion",
        "Space industry commercialization trends and investment patterns",
        "Pharmaceutical industry response to personalized medicine",
        "Retail technology transformation and consumer behavior changes",
        "Entertainment industry adaptation to streaming and digital platforms"
    ]
}


class ExampleQueryRunner:
    """Demonstrates research queries with the Deep Research Agent."""
    
    def __init__(self):
        self.console = Console()
        self.agent = None
    
    def initialize_agent(self):
        """Initialize the research agent."""
        try:
            self.agent = DeepResearchAgent()
            self.console.print("✅ Deep Research Agent initialized successfully!")
        except Exception as e:
            self.console.print(f"❌ Failed to initialize agent: {e}")
            raise
    
    def display_categories(self):
        """Display available query categories."""
        self.console.print(Panel(
            "[bold cyan]📚 Example Research Categories[/bold cyan]\n\n"
            "Choose from the following research areas:",
            title="Available Categories",
            border_style="blue"
        ))
        
        table = Table(title="Research Categories")
        table.add_column("Category", style="cyan", width=30)
        table.add_column("Sample Topics", style="white", width=50)
        
        for category, queries in EXAMPLE_QUERIES.items():
            sample_topics = "\n".join([f"• {q[:60]}..." if len(q) > 60 else f"• {q}" 
                                     for q in queries[:2]])
            table.add_row(category, sample_topics)
        
        self.console.print(table)
    
    def run_category_examples(self, category: str):
        """Run example queries from a specific category."""
        if category not in EXAMPLE_QUERIES:
            self.console.print(f"❌ Category '{category}' not found")
            return
        
        queries = EXAMPLE_QUERIES[category]
        
        self.console.print(Panel(
            f"[bold blue]🔍 Running Examples: {category}[/bold blue]\n\n"
            f"Will demonstrate {len(queries)} research queries",
            title="Category Research",
            border_style="blue"
        ))
        
        for i, query in enumerate(queries, 1):
            self.console.print(f"\n{'='*80}")
            self.console.print(f"📋 Example {i}/{len(queries)}: {category}")
            self.console.print(f"❓ Query: {query}")
            self.console.print('='*80)
            
            try:
                result = self.agent.research(query, interactive=True)
                self.console.print(f"\n📄 Result Preview: {result[:200]}...")
                
                # Ask if user wants to continue
                if i < len(queries):
                    continue_choice = Prompt.ask(
                        "\n🤔 Continue to next example?",
                        choices=["yes", "no", "skip"],
                        default="yes"
                    )
                    if continue_choice == "no":
                        break
                    elif continue_choice == "skip":
                        self.console.print("⏭️ Skipping to next category...")
                        break
                        
            except Exception as e:
                self.console.print(f"❌ Query failed: {e}")
    
    def run_interactive_examples(self):
        """Run interactive example selection."""
        self.console.print(Panel(
            "[bold cyan]🎯 Interactive Example Runner[/bold cyan]\n\n"
            "Select categories to explore research examples",
            title="Welcome",
            border_style="blue"
        ))
        
        while True:
            self.display_categories()
            
            # Get category choices
            category_list = list(EXAMPLE_QUERIES.keys())
            for i, category in enumerate(category_list, 1):
                self.console.print(f"{i}. {category}")
            
            choice = Prompt.ask(
                "\n🤔 Select a category (number), 'all' for all categories, or 'quit' to exit",
                default="1"
            )
            
            if choice.lower() in ["quit", "exit", "q"]:
                break
            elif choice.lower() == "all":
                for category in category_list:
                    self.run_category_examples(category)
                break
            else:
                try:
                    category_index = int(choice) - 1
                    if 0 <= category_index < len(category_list):
                        category = category_list[category_index]
                        self.run_category_examples(category)
                        
                        # Ask if user wants to continue
                        continue_choice = Prompt.ask(
                            "\n🤔 Explore another category?",
                            choices=["yes", "no"],
                            default="no"
                        )
                        if continue_choice == "no":
                            break
                    else:
                        self.console.print("❌ Invalid category number")
                except ValueError:
                    self.console.print("❌ Please enter a valid number")
    
    def run_single_query(self, query: str):
        """Run a single research query."""
        self.console.print(Panel(
            f"[bold blue]🔍 Single Query Research[/bold blue]\n\n"
            f"Query: {query}",
            title="Research Query",
            border_style="blue"
        ))
        
        try:
            result = self.agent.research(query, interactive=True)
            
            self.console.print("\n" + "="*80)
            self.console.print("📋 RESEARCH RESULTS")
            self.console.print("="*80)
            self.console.print(result)
            self.console.print("="*80)
            
        except Exception as e:
            self.console.print(f"❌ Research failed: {e}")
    
    def display_tips(self):
        """Display research tips and best practices."""
        tips = """[bold green]🎯 Research Tips for Best Results:[/bold green]

[bold]1. Be Specific:[/bold]
   • Instead of: "AI research"
   • Try: "AI safety research developments in 2024"

[bold]2. Include Context:[/bold]
   • Add timeframes: "recent", "2024", "latest"
   • Specify domains: "healthcare", "finance", "education"

[bold]3. Ask Focused Questions:[/bold]
   • "What are the challenges in..." 
   • "How has X impacted Y..."
   • "What trends are emerging in..."

[bold]4. Combine Topics:[/bold]
   • "AI applications in sustainable energy"
   • "Blockchain technology in supply chain management"

[bold]5. Request Analysis:[/bold]
   • "Analyze the impact of..."
   • "Compare different approaches to..."
   • "Evaluate the effectiveness of..."
"""
        
        self.console.print(Panel(tips, title="Research Tips", border_style="green"))


def main():
    """Main entry point for example queries."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Deep Research Agent - Example Queries",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python example_queries.py --interactive
  python example_queries.py --category "Technology & Science"
  python example_queries.py --query "quantum computing applications"
  python example_queries.py --tips
        """
    )
    
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run interactive example selection"
    )
    parser.add_argument(
        "--category", "-c",
        help="Run examples from a specific category"
    )
    parser.add_argument(
        "--query", "-q",
        help="Run a single research query"
    )
    parser.add_argument(
        "--tips", "-t",
        action="store_true",
        help="Display research tips and best practices"
    )
    parser.add_argument(
        "--list-categories",
        action="store_true",
        help="List all available categories"
    )
    
    args = parser.parse_args()
    
    # Validate environment
    if not os.getenv("EXA_API_KEY"):
        print("❌ EXA_API_KEY environment variable is required")
        print("Get your API key at: https://dashboard.exa.ai/api-keys")
        sys.exit(1)
    
    runner = ExampleQueryRunner()
    
    try:
        if args.list_categories:
            runner.display_categories()
            
        elif args.tips:
            runner.display_tips()
            
        elif args.query:
            runner.initialize_agent()
            runner.run_single_query(args.query)
            
        elif args.category:
            runner.initialize_agent()
            # Find matching category
            matching_category = None
            for category in EXAMPLE_QUERIES.keys():
                if args.category.lower() in category.lower():
                    matching_category = category
                    break
            
            if matching_category:
                runner.run_category_examples(matching_category)
            else:
                print(f"❌ Category '{args.category}' not found")
                runner.display_categories()
                
        elif args.interactive:
            runner.initialize_agent()
            runner.run_interactive_examples()
            
        else:
            # Default: show tips and categories
            runner.display_tips()
            runner.display_categories()
            
    except KeyboardInterrupt:
        print("\n👋 Example session interrupted. Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
