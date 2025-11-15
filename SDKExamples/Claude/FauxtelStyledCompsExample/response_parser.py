"""
Response parser module for extracting code from Claude's responses.
Parses structured responses and extracts component and CSS code.
"""
import re

def parse_claude_response(response_text):
    """
    Parse Claude's response to extract component code and CSS module code.

    Expected format:
    COMPONENT_FILE:
    ```tsx
    ... component code ...
    ```

    CSS_MODULE_FILE:
    ```css
    ... css code ...
    ```

    Args:
        response_text: The full text response from Claude

    Returns:
        tuple: (component_code, css_code) or (None, None) if parsing fails
    """
    # Extract component file code
    component_match = re.search(
        r'COMPONENT_FILE:\s*```(?:tsx|ts|jsx|js)\n(.*?)```',
        response_text,
        re.DOTALL
    )

    # Extract CSS module file code
    css_match = re.search(
        r'CSS_MODULE_FILE:\s*```css\n(.*?)```',
        response_text,
        re.DOTALL
    )

    component_code = component_match.group(1).strip() if component_match else None
    css_code = css_match.group(1).strip() if css_match else None

    return component_code, css_code
