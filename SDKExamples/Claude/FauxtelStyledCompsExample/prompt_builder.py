"""
Prompt builder module for creating conversion prompts for Claude.
Generates structured prompts for converting styled-components to CSS modules.
"""
import os

def create_conversion_prompt(file_path, file_content):
    """
    Create a prompt for Claude to convert styled-components to CSS modules.

    Args:
        file_path: Path to the component file
        file_content: Content of the component file

    Returns:
        str: Formatted prompt for Claude
    """
    # Get base name and extension
    base_name = os.path.basename(file_path)
    file_name_without_ext = os.path.splitext(base_name)[0]
    file_ext = os.path.splitext(base_name)[1]

    prompt = f"""You are tasked with converting a React component from styled-components to CSS modules.

FILE: {base_name}
CSS MODULE NAME: {file_name_without_ext}.module.css

Here is the current file content:

```{file_ext[1:]}
{file_content}
```

Please convert this file to use CSS modules instead of styled-components. Follow these requirements:

1. Remove the styled-components import
2. Create a CSS module with all the styles
3. Update the component to import and use the CSS module
4. Convert all styled components to regular HTML elements with className
5. Maintain all functionality, styles, media queries, animations, and hover states
6. Use camelCase for CSS class names

Please return your response in this EXACT format:

COMPONENT_FILE:
```{file_ext[1:]}
[Put the updated component code here]
```

CSS_MODULE_FILE:
```css
[Put the CSS module code here]
```

Do not include any additional explanation or text outside of this format."""

    return prompt
