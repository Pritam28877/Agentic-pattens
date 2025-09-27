import os
import re
import json
from openai import OpenAI
from dotenv import load_dotenv

# Remember to load the environment variables. You should have the OpenAI API Key in there :)
load_dotenv()

MODEL = "gpt-4o-mini"  # or "gpt-4o" for more powerful model
OPENAI_CLIENT = OpenAI()

# Define the System Prompt as a constant
TOOL_SYSTEM_PROMPT = """
You are a function calling AI model. You are provided with function signatures within <tools></tools> XML tags.
You may call one or more functions to assist with the user query. Don't make assumptions about what values to plug
into functions. Pay special attention to the properties 'types'. You should use those types as in a Python dict.
For each function call return a json object with function name and arguments within <tool_call></tool_call> XML tags as follows:

<tool_call>
{"name": <function-name>,"arguments": <args-dict>}
</tool_call>

Here are the available tools:

<tools>
{
    "name": "get_current_weather",
    "description": "Get the current weather in a given location location (str): The city and state, e.g. Madrid, Barcelona unit (str): The unit. It can take two values; 'celsius', 'fahrenheit'",
    "parameters": {
        "properties": {
            "location": {
                "type": "str"
            },
            "unit": {
                "type": "str"
            }
        }
    }
}
</tools>
"""

def get_current_weather(location: str, unit: str):
    """
    Get the current weather in a given location

    location (str): The city and state, e.g. Madrid, Barcelona
    unit (str): The unit. It can take two values; "celsius", "fahrenheit"
    """
    if location == "Madrid":
        return json.dumps({"temperature": 25, "unit": unit})
    else:
        return json.dumps({"temperature": 58, "unit": unit})

def extract_tool_calls(response_text: str):
    """
    Extract tool calls from the AI response using regex.
    
    Args:
        response_text (str): The AI response containing tool calls
        
    Returns:
        list: List of tool call dictionaries
    """
    tool_calls = []
    pattern = r'<tool_call>\s*({.*?})\s*</tool_call>'
    matches = re.findall(pattern, response_text, re.DOTALL)
    
    for match in matches:
        try:
            tool_call = json.loads(match)
            tool_calls.append(tool_call)
        except json.JSONDecodeError:
            print(f"Failed to parse tool call: {match}")
    
    return tool_calls

def execute_tool_call(tool_call: dict):
    """
    Execute a tool call based on the function name and arguments.
    
    Args:
        tool_call (dict): Dictionary containing 'name' and 'arguments'
        
    Returns:
        str: Result of the tool execution
    """
    function_name = tool_call.get("name")
    arguments = tool_call.get("arguments", {})
    
    if function_name == "get_current_weather":
        return get_current_weather(**arguments)
    else:
        return f"Unknown function: {function_name}"

def run_tool_agent(user_message: str, verbose: bool = True):
    """
    Run the tool agent with OpenAI.
    
    Args:
        user_message (str): The user's message/query
        verbose (bool): Whether to print detailed output
        
    Returns:
        str: Final response after tool execution
    """
    if verbose:
        print(f"🤖 User Query: {user_message}")
        print("-" * 50)
    
    # Create the conversation
    messages = [
        {"role": "system", "content": TOOL_SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]
    
    # Get AI response
    response = OPENAI_CLIENT.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.1
    )
    
    ai_response = response.choices[0].message.content
    
    if verbose:
        print(f"🧠 AI Response:\n{ai_response}")
        print("-" * 50)
    
    # Extract and execute tool calls
    tool_calls = extract_tool_calls(ai_response)
    
    if not tool_calls:
        if verbose:
            print("ℹ️  No tool calls found in response")
        return ai_response
    
    # Execute each tool call
    tool_results = []
    for i, tool_call in enumerate(tool_calls):
        if verbose:
            print(f"🔧 Executing Tool Call {i+1}: {tool_call['name']}")
            print(f"   Arguments: {tool_call['arguments']}")
        
        result = execute_tool_call(tool_call)
        tool_results.append(result)
        
        if verbose:
            print(f"   Result: {result}")
    
    # Create follow-up message with tool results
    tool_results_message = "Tool execution results:\n"
    for i, (tool_call, result) in enumerate(zip(tool_calls, tool_results)):
        tool_results_message += f"{i+1}. {tool_call['name']}: {result}\n"
    
    messages.append({"role": "assistant", "content": ai_response})
    messages.append({"role": "user", "content": tool_results_message + "\nPlease provide a final response based on these results."})
    
    # Get final response
    final_response = OPENAI_CLIENT.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.1
    )
    
    final_answer = final_response.choices[0].message.content
    
    if verbose:
        print("-" * 50)
        print(f"🎯 Final Answer:\n{final_answer}")
    
    return final_answer

# Example usage
if __name__ == "__main__":
    # Test the tool agent
    print("🌤️  OpenAI Tool Agent - Weather Example")
    print("=" * 50)
    
    # Example 1: Madrid weather
    result1 = run_tool_agent("What's the weather like in Madrid in celsius?")
    
    print("\n" + "=" * 50)
    
    # Example 2: Barcelona weather
    result2 = run_tool_agent("Can you tell me the temperature in Barcelona in fahrenheit?")
    
    print("\n" + "=" * 50)
    
    # Example 3: Multiple locations
    result3 = run_tool_agent("Compare the weather between Madrid and Barcelona, both in celsius")