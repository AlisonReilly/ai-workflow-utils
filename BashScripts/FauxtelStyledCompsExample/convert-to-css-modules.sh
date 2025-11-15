#!/bin/bash

# Configuration: Change this to control how many files to process
# Set to 1 for testing, 10 for batch, or 999999 for all files
MAX_FILES=1

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# File to track processed files
TRACKING_FILE=".conversion-progress.txt"

# Create tracking file if it doesn't exist
touch "$TRACKING_FILE"

echo -e "${BLUE}=== Styled Components to CSS Modules Converter ===${NC}"
echo -e "${BLUE}Looking for files with styled-components imports...${NC}\n"

# Find all files with styled-components imports
FILES=$(grep -rl "from ['\"]styled-components['\"]" \
  --include="*.tsx" \
  --include="*.ts" \
  --include="*.jsx" \
  --include="*.js" \
  src/ 2>/dev/null)

# Convert to array
mapfile -t FILE_ARRAY <<< "$FILES"

# Remove empty elements
FILE_ARRAY=("${FILE_ARRAY[@]}")

TOTAL_FILES=${#FILE_ARRAY[@]}

if [ $TOTAL_FILES -eq 0 ]; then
  echo -e "${GREEN}No files with styled-components imports found!${NC}"
  exit 0
fi

echo -e "${YELLOW}Found $TOTAL_FILES files with styled-components imports${NC}"
echo -e "${YELLOW}MAX_FILES is set to: $MAX_FILES${NC}\n"

# Process files up to MAX_FILES limit
PROCESSED=0
SKIPPED=0

for FILE_PATH in "${FILE_ARRAY[@]}"; do
  # Skip if empty
  [ -z "$FILE_PATH" ] && continue

  # Check if already processed
  if grep -Fxq "$FILE_PATH" "$TRACKING_FILE"; then
    ((SKIPPED++))
    continue
  fi

  # Stop if we've hit the limit
  if [ $PROCESSED -ge $MAX_FILES ]; then
    break
  fi

  # Get the base name and directory
  DIR_NAME=$(dirname "$FILE_PATH")
  BASE_NAME=$(basename "$FILE_PATH")
  FILE_NAME="${BASE_NAME%.*}"

  # Determine the CSS module path
  CSS_MODULE_PATH="${DIR_NAME}/${FILE_NAME}.module.css"

  echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
  echo -e "${GREEN}File $((PROCESSED + 1)) of $MAX_FILES${NC}"
  echo -e "${BLUE}Component File:${NC} $FILE_PATH"
  echo -e "${BLUE}CSS Module:${NC} $CSS_MODULE_PATH"
  echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}\n"

  # Output the file content for reference
  echo -e "${YELLOW}Current file content:${NC}"
  echo "---"
  cat "$FILE_PATH"
  echo -e "\n---\n"

  # Instructions for Claude
  echo -e "${BLUE}INSTRUCTIONS FOR CONVERSION:${NC}"
  echo "1. Convert all styled-components to CSS modules"
  echo "2. Create: $CSS_MODULE_PATH"
  echo "3. Update: $FILE_PATH to import and use the CSS module"
  echo "4. Remove styled-components import"
  echo "5. Maintain all existing functionality"
  echo ""
  echo -e "${YELLOW}Waiting for conversion...${NC}\n"

  # Mark as processed
  echo "$FILE_PATH" >> "$TRACKING_FILE"
  ((PROCESSED++))

  # If not the last file in this batch, wait for user to continue
  if [ $PROCESSED -lt $MAX_FILES ] && [ $PROCESSED -lt $TOTAL_FILES ]; then
    echo -e "${YELLOW}Press Enter when conversion is complete to continue to next file, or Ctrl+C to stop...${NC}"
    read -r
  fi
done

echo -e "\n${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}Batch Complete!${NC}"
echo -e "${GREEN}Processed: $PROCESSED files${NC}"
echo -e "${YELLOW}Skipped (already done): $SKIPPED files${NC}"
echo -e "${BLUE}Remaining: $((TOTAL_FILES - PROCESSED - SKIPPED)) files${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}\n"

if [ $((TOTAL_FILES - PROCESSED - SKIPPED)) -gt 0 ]; then
  echo -e "${YELLOW}To continue, run this script again or increase MAX_FILES${NC}"
  echo -e "${YELLOW}To reset progress: rm $TRACKING_FILE${NC}"
fi
