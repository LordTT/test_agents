#!/bin/bash

# Run all tests
python -m pytest test_agent.py -v
python -m pytest test_html_validation.py -v