from typing import List, Dict, Any
from collections import deque


def build_prompt_structure(prompt: str, role: str) -> Dict[str, str]:
    """
    Builds a prompt structure for chat completions.
    
    Args:
        prompt (str): The content of the message
        role (str): The role of the message sender (system, user, assistant)
    
    Returns:
        Dict[str, str]: A dictionary with role and content keys
    """
    return {"role": role, "content": prompt}


def completions_create(client, history: List[Dict[str, str]], model: str) -> str:
    """
    Creates a completion using OpenAI client.
    
    Args:
        client: OpenAI client instance
        history (List[Dict[str, str]]): List of messages forming the conversation history
        model (str): The model name to use for completion
    
    Returns:
        str: The generated response content
    """
    response = client.chat.completions.create(
        messages=history,
        model=model
    )
    return response.choices[0].message.content


def update_chat_history(history, message: str, role: str) -> None:
    """
    Updates the chat history with a new message.
    
    Args:
        history: The chat history object (could be list or FixedFirstChatHistory)
        message (str): The message content to add
        role (str): The role of the message sender
    """
    new_message = build_prompt_structure(message, role)
    if hasattr(history, 'append'):
        history.append(new_message)
    else:
        # For FixedFirstChatHistory objects
        history.add_message(new_message)


class FixedFirstChatHistory:
    """
    A chat history implementation that maintains a fixed first message (usually system prompt)
    and keeps only the most recent messages up to a specified total length.
    """
    
    def __init__(self, initial_messages: List[Dict[str, str]], total_length: int = 3):
        """
        Initialize the fixed first chat history.
        
        Args:
            initial_messages (List[Dict[str, str]]): Initial messages to start with
            total_length (int): Maximum number of messages to keep
        """
        self.total_length = total_length
        self.messages = deque(initial_messages, maxlen=total_length)
        self.fixed_first = initial_messages[0] if initial_messages else None
    
    def append(self, message: Dict[str, str]) -> None:
        """
        Add a message to the history, maintaining the fixed first message.
        
        Args:
            message (Dict[str, str]): The message to add
        """
        self.add_message(message)
    
    def add_message(self, message: Dict[str, str]) -> None:
        """
        Add a message to the history, maintaining the fixed first message.
        
        Args:
            message (Dict[str, str]): The message to add
        """
        if len(self.messages) >= self.total_length and self.fixed_first:
            # Remove the oldest message (but keep the first one)
            temp_messages = list(self.messages)
            temp_messages = [self.fixed_first] + temp_messages[1:-1] + [message]
            self.messages = deque(temp_messages, maxlen=self.total_length)
        else:
            self.messages.append(message)
    
    def __iter__(self):
        """Make the object iterable."""
        return iter(self.messages)
    
    def __len__(self):
        """Return the length of the message history."""
        return len(self.messages)
    
    def __getitem__(self, index):
        """Allow indexing into the message history."""
        return list(self.messages)[index]