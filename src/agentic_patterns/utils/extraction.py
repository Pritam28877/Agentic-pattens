import re
from typing import NamedTuple, List


class ExtractionResult(NamedTuple):
    """
    Result of tag content extraction.
    
    Attributes:
        found (bool): Whether any content was found
        content (List[str]): List of extracted content strings
    """
    found: bool
    content: List[str]


def extract_tag_content(text: str, tag_name: str) -> ExtractionResult:
    """
    Extract content from XML-like tags in text.
    
    Args:
        text (str): The text to search in
        tag_name (str): The name of the tag to extract (without < >)
        
    Returns:
        ExtractionResult: Named tuple with found status and content list
        
    Example:
        >>> text = "Some text <tool_call>content1</tool_call> more text <tool_call>content2</tool_call>"
        >>> result = extract_tag_content(text, "tool_call")
        >>> result.found
        True
        >>> result.content
        ['content1', 'content2']
    """
    # Create pattern to match opening and closing tags with content
    pattern = rf'<{tag_name}>\s*(.*?)\s*</{tag_name}>'
    
    # Find all matches using DOTALL flag to match across newlines
    matches = re.findall(pattern, text, re.DOTALL)
    
    # Clean up whitespace from matches
    cleaned_matches = [match.strip() for match in matches]
    
    return ExtractionResult(
        found=len(cleaned_matches) > 0,
        content=cleaned_matches
    )


def extract_json_from_tags(text: str, tag_name: str) -> ExtractionResult:
    """
    Extract and validate JSON content from XML-like tags.
    
    Args:
        text (str): The text to search in
        tag_name (str): The name of the tag to extract (without < >)
        
    Returns:
        ExtractionResult: Named tuple with found status and valid JSON strings
    """
    import json
    
    result = extract_tag_content(text, tag_name)
    
    if not result.found:
        return result
    
    valid_json_content = []
    for content in result.content:
        try:
            # Try to parse as JSON to validate
            json.loads(content)
            valid_json_content.append(content)
        except json.JSONDecodeError:
            # Skip invalid JSON
            continue
    
    return ExtractionResult(
        found=len(valid_json_content) > 0,
        content=valid_json_content
    )