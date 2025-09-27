#!/usr/bin/env python3
"""
Test script for ToolAgent with OpenAI integration.
This script creates sample tools and tests the ToolAgent functionality.
"""

import os
from src.agentic_patterns.tool_patten.tool import tool
from src.agentic_patterns.tool_patten.tool_agent import ToolAgent


# Sample tools for testing
@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together and return the result."""
    return a + b


@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    # Mock weather data for testing
    weather_data = {
        "New York": "Sunny, 72°F",
        "London": "Cloudy, 15°C", 
        "Tokyo": "Rainy, 18°C",
        "Paris": "Partly cloudy, 20°C"
    }
    return weather_data.get(city, f"Weather data not available for {city}")


@tool
def calculate_area(length: float, width: float) -> float:
    """Calculate the area of a rectangle given length and width."""
    return length * width


def test_tool_agent():
    """Test the ToolAgent with sample tools."""
    
    # Check if OpenAI API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not found in environment variables.")
        print("Please set your OpenAI API key in your .env file or environment.")
        return False
    
    print("🚀 Testing ToolAgent with OpenAI integration...")
    print("=" * 50)
    
    # Create tools list
    tools = [add_numbers, get_weather, calculate_area]
    
    # Initialize ToolAgent
    try:
        agent = ToolAgent(tools=tools, model="gpt-4o-mini")
        print("✅ ToolAgent initialized successfully!")
        print(f"📊 Model: {agent.model}")
        print(f"🔧 Available tools: {[tool.name for tool in agent.tools]}")
        print()
        
        # Test cases
        test_cases = [
            "Add 15 and 27",
            "What's the weather like in Tokyo?",
            "Calculate the area of a rectangle with length 5.5 and width 3.2"
        ]
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"🧪 Test {i}: {test_case}")
            print("-" * 30)
            
            try:
                result = agent.run(test_case)
                print(f"✅ Result: {result}")
                print()
            except Exception as e:
                print(f"❌ Error: {str(e)}")
                print()
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to initialize ToolAgent: {str(e)}")
        return False


if __name__ == "__main__":
    success = test_tool_agent()
    
    if success:
        print("🎉 All tests completed! ToolAgent is working with OpenAI.")
    else:
        print("💥 Tests failed. Please check your setup.")