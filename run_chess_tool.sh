#!/bin/bash

# Chess Tool Runner Script
# This script activates the virtual environment and runs the chess analyzer

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Change to the project directory
cd "$SCRIPT_DIR"

# Activate virtual environment
source venv/bin/activate

# Run the chess tool with all arguments passed through
python main.py "$@"
