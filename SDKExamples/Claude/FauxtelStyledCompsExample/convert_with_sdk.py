"""
Main orchestration script for converting styled-components to CSS modules.
Uses Claude SDK to automate the conversion process.
"""
import os
import asyncio
from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions
from find_styled_components import find_styled_components
from tracking import load_tracking, mark_as_processed
from claude_client import call_claude_for_conversion
from file_writer import write_converted_files, read_file_content

# ============================================================================
# CONFIGURATION: Change this to control how many files to process
# Set to 1 for testing, 10 for batch, or 999999 for all files
# ============================================================================
MAX_FILES = 1

# ============================================================================
# FILE CONVERSION ORCHESTRATION
# ============================================================================

async def convert_file(client, file_path):
    """
    Orchestrate the conversion of a single file from styled-components to CSS modules.

    Args:
        client: ClaudeSDKClient instance
        file_path: Path to the component file to convert

    Returns:
        bool: True if conversion was successful, False otherwise
    """
    print(f"\n{'='*60}")
    print(f"Processing: {file_path}")
    print(f"{'='*60}")

    # Read the file content
    file_content = read_file_content(file_path)
    if not file_content:
        return False

    # Call Claude to get conversion
    component_code, css_code = await call_claude_for_conversion(client, file_path, file_content)

    if not component_code or not css_code:
        return False

    # Write the converted files
    success = write_converted_files(file_path, component_code, css_code)

    if success:
        print("✅ Conversion successful!")

    return success

# ============================================================================
# MAIN EXECUTION
# ============================================================================

async def main():
    """Main function to orchestrate the conversion process"""

    print("🔍 Styled Components to CSS Modules Converter (SDK)")
    print(f"📊 MAX_FILES setting: {MAX_FILES}")
    print("="*60)

    # Get the root directory for search
    ROOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fauxtel-frontend", "src")

    # Find all files with styled-components
    print(f"🔎 Scanning for styled-components in: {ROOT_DIR}")
    found_files = find_styled_components(ROOT_DIR, write_json=False)

    print(f"\n📂 Found {len(found_files)} total files with styled-components")

    # Load tracking to skip already processed files
    processed_files = load_tracking()
    print(f"✓ Already processed: {len(processed_files)} files")

    # Filter out already processed files
    files_to_process = [
        f for f in found_files
        if f['sourceCode'] not in processed_files
    ][:MAX_FILES]

    remaining = len(found_files) - len(processed_files)
    print(f"🎯 Files to process in this run: {len(files_to_process)}")
    print(f"📋 Remaining after this run: {remaining - len(files_to_process)}")

    if not files_to_process:
        print("\n✨ No files to process! All done or increase MAX_FILES.")
        print(f"💡 To reset progress: rm .sdk-conversion-progress.txt")
        return

    # Configure Claude SDK options
    options = ClaudeAgentOptions(
        allowed_tools=[],  # We don't need tools for this task
        permission_mode="bypassPermissions",  # Fully automated, no prompts
        cwd=ROOT_DIR
    )

    # Create Claude SDK client
    print("\n🤖 Initializing Claude SDK Client...")

    success_count = 0
    fail_count = 0

    async with ClaudeSDKClient(options=options) as client:
        # Process each file
        for idx, file_obj in enumerate(files_to_process, 1):
            file_path = file_obj['sourceCode']

            print(f"\n{'#'*60}")
            print(f"# File {idx}/{len(files_to_process)}")
            print(f"{'#'*60}")

            success = await convert_file(client, file_path)

            if success:
                success_count += 1
                mark_as_processed(file_path)
            else:
                fail_count += 1

            print()

    # Summary
    print("\n" + "="*60)
    print("📊 CONVERSION SUMMARY")
    print("="*60)
    print(f"✅ Successful: {success_count}")
    print(f"❌ Failed: {fail_count}")
    print(f"📁 Total processed: {success_count + fail_count}")
    print(f"🔄 Remaining: {remaining - len(files_to_process)}")
    print("="*60)

    if remaining - len(files_to_process) > 0:
        print(f"\n💡 To continue, run this script again or increase MAX_FILES")
        print(f"💡 To reset progress: rm .sdk-conversion-progress.txt")

if __name__ == "__main__":
    asyncio.run(main())
