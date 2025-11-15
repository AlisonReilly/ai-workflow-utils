#!/bin/bash

# Configuration: Change this to control how many files to process
# Set to 1 for testing, 10 for batch, or 999999 for all files
MAX_FILES=1

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# File to track processed files
TRACKING_FILE=".conversion-progress.txt"

# Create tracking file if it doesn't exist
touch "$TRACKING_FILE"

echo -e "${BLUE}=== Styled Components to CSS Modules Converter (Auto) ===${NC}"
echo -e "${BLUE}Scanning for files with styled-components imports...${NC}\n"

# Find all files with styled-components imports
FILES=$(grep -rl "from ['\"]styled-components['\"]" \
  --include="*.tsx" \
  --include="*.ts" \
  --include="*.jsx" \
  --include="*.js" \
  src/ 2>/dev/null)

# Convert to array
mapfile -t FILE_ARRAY <<< "$FILES"

TOTAL_FILES=${#FILE_ARRAY[@]}

if [ $TOTAL_FILES -eq 0 ]; then
  echo -e "${GREEN}No files with styled-components imports found!${NC}"
  exit 0
fi

echo -e "${YELLOW}Found $TOTAL_FILES total files with styled-components${NC}"
echo -e "${YELLOW}MAX_FILES setting: $MAX_FILES${NC}"
echo -e "${YELLOW}Tracking file: $TRACKING_FILE${NC}\n"

# Collect files to process
TO_PROCESS=()
SKIPPED=0

for FILE_PATH in "${FILE_ARRAY[@]}"; do
  # Skip if empty
  [ -z "$FILE_PATH" ] && continue

  # Check if already processed
  if grep -Fxq "$FILE_PATH" "$TRACKING_FILE"; then
    ((SKIPPED++))
    continue
  fi

  # Add to processing list if under limit
  if [ ${#TO_PROCESS[@]} -lt $MAX_FILES ]; then
    TO_PROCESS+=("$FILE_PATH")
  fi
done

PROCESS_COUNT=${#TO_PROCESS[@]}

echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}Batch Summary${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}To Process: $PROCESS_COUNT${NC}"
echo -e "${YELLOW}Already Done: $SKIPPED${NC}"
echo -e "${RED}Remaining After: $((TOTAL_FILES - PROCESS_COUNT - SKIPPED))${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}\n"

if [ $PROCESS_COUNT -eq 0 ]; then
  echo -e "${GREEN}No files to process in this batch!${NC}"
  echo -e "${YELLOW}To reset progress: rm $TRACKING_FILE${NC}"
  exit 0
fi

# Output files in a machine-readable format for Claude
echo -e "${BLUE}FILES_TO_CONVERT_START${NC}"

for i in "${!TO_PROCESS[@]}"; do
  FILE_PATH="${TO_PROCESS[$i]}"
  DIR_NAME=$(dirname "$FILE_PATH")
  BASE_NAME=$(basename "$FILE_PATH")
  FILE_NAME="${BASE_NAME%.*}"
  FILE_EXT="${BASE_NAME##*.}"
  CSS_MODULE_PATH="${DIR_NAME}/${FILE_NAME}.module.css"

  echo "---FILE_ENTRY---"
  echo "INDEX:$((i + 1))"
  echo "TOTAL:$PROCESS_COUNT"
  echo "SOURCE:$FILE_PATH"
  echo "TARGET:$CSS_MODULE_PATH"
  echo "NAME:$FILE_NAME"
  echo "EXT:$FILE_EXT"
done

echo -e "${BLUE}FILES_TO_CONVERT_END${NC}\n"

# Output instruction summary
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}Claude: Please process the $PROCESS_COUNT file(s) listed above${NC}"
echo -e "${YELLOW}For each file:${NC}"
echo -e "${YELLOW}  1. Read the SOURCE file${NC}"
echo -e "${YELLOW}  2. Create the TARGET CSS module${NC}"
echo -e "${YELLOW}  3. Update SOURCE to use CSS modules${NC}"
echo -e "${YELLOW}  4. Remove styled-components import${NC}"
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}\n"

# Mark files as processed
for FILE_PATH in "${TO_PROCESS[@]}"; do
  echo "$FILE_PATH" >> "$TRACKING_FILE"
done

echo -e "${GREEN}Files marked as queued for processing${NC}"
echo -e "${YELLOW}Run this script again after conversion to get next batch${NC}"
echo -e "${YELLOW}To reset progress: rm $TRACKING_FILE${NC}"
