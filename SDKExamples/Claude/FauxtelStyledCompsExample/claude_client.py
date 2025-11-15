"""
Claude client module for interacting with the Claude SDK.
Handles all communication with Claude for code conversion.
"""
from claude_agent_sdk import AssistantMessage, TextBlock
from prompt_builder import create_conversion_prompt
from response_parser import parse_claude_response

async def call_claude_for_conversion(client, file_path, file_content):
    """
    Call Claude SDK to convert a file from styled-components to CSS modules.

    Args:
        client: ClaudeSDKClient instance
        file_path: Path to the component file
        file_content: Content of the component file

    Returns:
        tuple: (component_code, css_code) or (None, None) if conversion fails
    """
    print("🤖 Sending query to Claude...")

    # Create the prompt
    prompt = create_conversion_prompt(file_path, file_content)

    try:
        # Send query to Claude
        await client.query(prompt)

        # Collect the full response
        response_text = ""
        async for message in client.receive_response():
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        response_text += block.text

    except Exception as e:
        print(f"❌ Error during Claude session: {e}")
        return None, None

    # Parse the response
    print("📝 Parsing response...")
    component_code, css_code = parse_claude_response(response_text)

    if not component_code or not css_code:
        print("❌ Failed to parse response. Response format may be incorrect.")
        print("\n--- Raw Response ---")
        print(response_text)
        print("--- End Raw Response ---\n")
        return None, None

    return component_code, css_code
