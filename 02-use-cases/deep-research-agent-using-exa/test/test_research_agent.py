#!/usr/bin/env python3
"""
Test script for the Deep Research Agent

This script provides various ways to test the research agent functionality.
"""

import os
import sys
import time
import argparse
from typing import List, Dict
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
    from rich.progress import track
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please install required packages: pip install -r requirements.txt")
    sys.exit(1)


class ResearchAgentTester:
    """Test suite for the Deep Research Agent."""
    
    def __init__(self):
        self.console = Console()
        self.test_results = []
    
    def run_basic_test(self, query: str = None) -> bool:
        """Run a basic functionality test."""
        test_query = query or "latest developments in quantum computing"
        
        self.console.print(Panel(
            f"[bold blue]🧪 Basic Functionality Test[/bold blue]\n\n"
            f"Query: {test_query}",
            title="Test 1: Basic Research",
            border_style="blue"
        ))
        
        try:
            agent = DeepResearchAgent()
            start_time = time.time()
            
            result = agent.research(test_query, interactive=False)
            
            end_time = time.time()
            duration = end_time - start_time
            
            success = len(result) > 100  # Basic check for substantial output
            
            self.test_results.append({
                "test": "Basic Research",
                "query": test_query,
                "success": success,
                "duration": duration,
                "result_length": len(result)
            })
            
            if success:
                self.console.print("✅ Basic test passed!")
                self.console.print(f"⏱️  Duration: {duration:.2f}s")
                self.console.print(f"📝 Result length: {len(result)} characters")
            else:
                self.console.print("❌ Basic test failed - insufficient output")
                
            return success
            
        except Exception as e:
            self.console.print(f"❌ Basic test failed with error: {e}")
            return False
    
    def run_model_test(self, models: List[str] = None) -> Dict[str, bool]:
        """Test different model configurations."""
        if models is None:
            models = [
                "anthropic.claude-3-5-sonnet-20241022-v2:0",
                "anthropic.claude-3-haiku-20240307-v1:0"
            ]
        
        self.console.print(Panel(
            f"[bold blue]🤖 Model Compatibility Test[/bold blue]\n\n"
            f"Testing {len(models)} models",
            title="Test 2: Model Testing",
            border_style="blue"
        ))
        
        results = {}
        test_query = "AI safety research overview"
        
        for model in track(models, description="Testing models..."):
            try:
                agent = DeepResearchAgent(model_id=model)
                result = agent.research(test_query, interactive=False)
                
                success = len(result) > 50
                results[model] = success
                
                if success:
                    self.console.print(f"✅ {model}: Working")
                else:
                    self.console.print(f"❌ {model}: Insufficient output")
                    
            except Exception as e:
                self.console.print(f"❌ {model}: Failed ({str(e)[:50]}...)")
                results[model] = False
        
        return results
    
    def run_comprehensive_test(self, queries: List[str] = None) -> Dict[str, Dict]:
        """Run comprehensive tests with various query types."""
        if queries is None:
            queries = [
                "sustainable energy trends 2024",
                "AI regulation developments globally",
                "quantum computing healthcare applications",
                "remote work impact on productivity",
                "blockchain technology beyond cryptocurrency"
            ]
        
        self.console.print(Panel(
            f"[bold blue]🔬 Comprehensive Research Test[/bold blue]\n\n"
            f"Testing {len(queries)} different research topics",
            title="Test 3: Comprehensive Testing",
            border_style="blue"
        ))
        
        results = {}
        agent = DeepResearchAgent()
        
        for query in track(queries, description="Running research queries..."):
            start_time = time.time()
            
            try:
                result = agent.research(query, interactive=False)
                end_time = time.time()
                
                results[query] = {
                    "success": True,
                    "duration": end_time - start_time,
                    "result_length": len(result),
                    "error": None
                }
                
                self.console.print(f"✅ '{query[:30]}...': {len(result)} chars in {end_time - start_time:.1f}s")
                
            except Exception as e:
                results[query] = {
                    "success": False,
                    "duration": time.time() - start_time,
                    "result_length": 0,
                    "error": str(e)
                }
                
                self.console.print(f"❌ '{query[:30]}...': Failed ({str(e)[:30]}...)")
        
        return results
    
    def run_performance_benchmark(self, iterations: int = 3) -> Dict:
        """Run performance benchmark tests."""
        self.console.print(Panel(
            f"[bold blue]⚡ Performance Benchmark[/bold blue]\n\n"
            f"Running {iterations} iterations",
            title="Test 4: Performance",
            border_style="blue"
        ))
        
        benchmark_query = "machine learning applications in healthcare"
        agent = DeepResearchAgent()
        
        durations = []
        result_lengths = []
        
        for i in track(range(iterations), description="Running benchmark..."):
            start_time = time.time()
            
            try:
                result = agent.research(benchmark_query, interactive=False)
                end_time = time.time()
                
                duration = end_time - start_time
                durations.append(duration)
                result_lengths.append(len(result))
                
            except Exception as e:
                self.console.print(f"❌ Benchmark iteration {i+1} failed: {e}")
        
        if durations:
            avg_duration = sum(durations) / len(durations)
            avg_length = sum(result_lengths) / len(result_lengths)
            
            benchmark_results = {
                "iterations": iterations,
                "avg_duration": avg_duration,
                "avg_result_length": avg_length,
                "min_duration": min(durations),
                "max_duration": max(durations),
                "success_rate": len(durations) / iterations
            }
            
            self.console.print(f"📊 Average duration: {avg_duration:.2f}s")
            self.console.print(f"📝 Average result length: {avg_length:.0f} chars")
            self.console.print(f"⚡ Success rate: {benchmark_results['success_rate']:.1%}")
            
            return benchmark_results
        else:
            return {"error": "All benchmark iterations failed"}
    
    def display_summary(self):
        """Display a summary of all test results."""
        self.console.print("\n" + "="*80)
        self.console.print(Panel(
            "[bold green]🎯 Test Summary[/bold green]",
            title="Results",
            border_style="green"
        ))
        
        if self.test_results:
            table = Table(title="Test Results")
            table.add_column("Test", style="cyan")
            table.add_column("Status", style="green")
            table.add_column("Duration", style="yellow")
            table.add_column("Details", style="white")
            
            for result in self.test_results:
                status = "✅ PASS" if result["success"] else "❌ FAIL"
                duration = f"{result['duration']:.2f}s"
                details = f"{result.get('result_length', 0)} chars"
                
                table.add_row(
                    result["test"],
                    status,
                    duration,
                    details
                )
            
            self.console.print(table)
        else:
            self.console.print("No test results to display")


def main():
    """Main entry point for the test script."""
    parser = argparse.ArgumentParser(
        description="Test the Deep Research Agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python test_research_agent.py --basic
  python test_research_agent.py --comprehensive
  python test_research_agent.py --benchmark
  python test_research_agent.py --query "AI safety research"
  python test_research_agent.py --all
        """
    )
    
    parser.add_argument(
        "--basic", "-b",
        action="store_true",
        help="Run basic functionality test"
    )
    parser.add_argument(
        "--models", "-m",
        action="store_true", 
        help="Test different model configurations"
    )
    parser.add_argument(
        "--comprehensive", "-c",
        action="store_true",
        help="Run comprehensive tests with multiple queries"
    )
    parser.add_argument(
        "--benchmark", "-p",
        action="store_true",
        help="Run performance benchmark"
    )
    parser.add_argument(
        "--all", "-a",
        action="store_true",
        help="Run all tests"
    )
    parser.add_argument(
        "--query", "-q",
        help="Test with a specific query"
    )
    parser.add_argument(
        "--iterations",
        type=int,
        default=3,
        help="Number of iterations for benchmark (default: 3)"
    )
    
    args = parser.parse_args()
    
    # Validate environment
    if not os.getenv("EXA_API_KEY"):
        print("❌ EXA_API_KEY environment variable is required")
        print("Get your API key at: https://dashboard.exa.ai/api-keys")
        sys.exit(1)
    
    tester = ResearchAgentTester()
    
    try:
        if args.all:
            # Run all tests
            tester.run_basic_test()
            tester.run_model_test()
            tester.run_comprehensive_test()
            tester.run_performance_benchmark(args.iterations)
            
        elif args.basic:
            tester.run_basic_test(args.query)
            
        elif args.models:
            tester.run_model_test()
            
        elif args.comprehensive:
            tester.run_comprehensive_test()
            
        elif args.benchmark:
            tester.run_performance_benchmark(args.iterations)
            
        elif args.query:
            tester.run_basic_test(args.query)
            
        else:
            # Default: run basic test
            tester.run_basic_test()
        
        # Display summary
        tester.display_summary()
        
    except KeyboardInterrupt:
        print("\n🛑 Testing interrupted by user")
    except Exception as e:
        print(f"❌ Testing failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
