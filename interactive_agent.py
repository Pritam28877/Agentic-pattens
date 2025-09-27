#!/usr/bin/env python3
"""
Interactive ReflectionAgent CLI.

Run this script to interact with the ReflectionAgent in real-time.
"""

import os
from dotenv import load_dotenv
from src.agentic_patterns.reflection_patten.reflection_agent import ReflectionAgent

# Load environment variables
load_dotenv()

def main():
    """Interactive CLI for the ReflectionAgent."""
    
    # Check API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found!")
        print("Please set your OpenAI API key in a .env file or environment variable.")
        return
    
    print("🤖 ReflectionAgent Interactive CLI")
    print("=" * 40)
    print("Type 'quit' or 'exit' to stop")
    print("Type 'help' for available commands")
    print("=" * 40)
    
    # Initialize agent
    agent = ReflectionAgent(model="gpt-4o-mini")
    
    while True:
        try:
            # Get user input
            user_input = input("\n💬 Your request: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            if user_input.lower() == 'help':
                print_help()
                continue
            
            if not user_input:
                print("⚠️  Please enter a request.")
                continue
            
            # Get optional parameters
            print("\n⚙️  Optional settings (press Enter for defaults):")
            
            try:
                n_steps = input("Number of reflection steps (default: 3): ").strip()
                n_steps = int(n_steps) if n_steps else 3
            except ValueError:
                n_steps = 3
            
            verbose_input = input("Verbose mode? (y/n, default: y): ").strip().lower()
            verbose = 1 if verbose_input in ['', 'y', 'yes'] else 0
            
            print(f"\n🔄 Running agent with {n_steps} reflection steps...")
            print("-" * 50)
            
            # Run the agent
            result = agent.run(
                user_msg=user_input,
                n_steps=n_steps,
                verbose=verbose
            )
            
            print("\n" + "=" * 50)
            print("🎯 FINAL RESULT:")
            print("=" * 50)
            print(result)
            print("=" * 50)
            
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted by user. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again.")

def print_help():
    """Print help information."""
    help_text = """
📖 HELP - ReflectionAgent Commands:

Basic Usage:
- Enter any request/question and the agent will generate and refine the response
- The agent will go through multiple reflection cycles to improve the output

Available Commands:
- 'help' - Show this help message
- 'quit', 'exit', 'q' - Exit the program

Parameters:
- Number of reflection steps: How many times the agent will refine its response (default: 3)
- Verbose mode: Whether to show the generation and reflection process (default: yes)

Examples:
- "Write a Python function to sort a list"
- "Create a REST API endpoint for user authentication"
- "Explain how machine learning works"
- "Write a poem about coding"

Tips:
- Be specific in your requests for better results
- Use verbose mode to see how the agent improves its responses
- More reflection steps = more refined output (but takes longer)
"""
    print(help_text)

if __name__ == "__main__":
    main()