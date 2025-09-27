#!/usr/bin/env python3
"""
Example usage of the ReflectionAgent with OpenAI.

This script demonstrates how to:
1. Initialize the ReflectionAgent
2. Call the agent with different parameters
3. Handle the response
"""

import os
from dotenv import load_dotenv
from src.agentic_patterns.reflection_patten.reflection_agent import ReflectionAgent

# Load environment variables
load_dotenv()

def main():
    """Main function demonstrating ReflectionAgent usage."""
    
    # Ensure OpenAI API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in environment variables!")
        print("Please set your OpenAI API key in a .env file or environment variable.")
        return
    
    print("🤖 Initializing ReflectionAgent with OpenAI...")
    
    # Initialize the agent
    agent = ReflectionAgent(model="gpt-4o-mini")  # or "gpt-4o" for more powerful model
    
    # Example 1: Basic usage
    print("\n" + "="*50)
    print("📝 EXAMPLE 1: Basic Code Generation")
    print("="*50)
    
    user_request = "Write a Python function to calculate the factorial of a number using recursion."
    
    result = agent.run(
        user_msg=user_request,
        n_steps=3,  # Number of reflection cycles
        verbose=1   # Show the generation and reflection steps
    )
    
    print(f"\n🎯 Final Result:\n{result}")
    
    # Example 2: Custom system prompts
    print("\n" + "="*50)
    print("📝 EXAMPLE 2: Custom System Prompts")
    print("="*50)
    
    custom_generation_prompt = """
    You are an expert Python developer who writes clean, well-documented code.
    Always include docstrings and type hints.
    """
    
    custom_reflection_prompt = """
    You are a senior code reviewer. Focus on:
    - Code efficiency and performance
    - Best practices and conventions
    - Security considerations
    - Documentation quality
    """
    
    user_request_2 = "Create a class for managing a simple todo list with add, remove, and list methods."
    
    result_2 = agent.run(
        user_msg=user_request_2,
        generation_system_prompt=custom_generation_prompt,
        reflection_system_prompt=custom_reflection_prompt,
        n_steps=2,
        verbose=1
    )
    
    print(f"\n🎯 Final Result:\n{result_2}")
    
    # Example 3: Silent mode (no verbose output)
    print("\n" + "="*50)
    print("📝 EXAMPLE 3: Silent Mode")
    print("="*50)
    
    user_request_3 = "Write a function to find the longest word in a sentence."
    
    result_3 = agent.run(
        user_msg=user_request_3,
        n_steps=2,
        verbose=0  # Silent mode
    )
    
    print(f"🎯 Final Result (Silent Mode):\n{result_3}")

if __name__ == "__main__":
    main()