#!/bin/bash
# Creates the .env virtualenv used by the makefile targets and installs the pinned dependencies.
set -e
cd "$(dirname "$0")"
python3 -m venv .env
source .env/bin/activate
pip install -r ../requirements.txt

# sudo apt-get install python3-tk # needed to open plot windows on some Linux distributions
