#!/bin/bash
echo "Running all tests..."

echo "Testing agent module..."
python -m unittest test_agent -v

echo "Testing server module..."
python -m unittest test_server -v

echo "Testing UI functionality..."
python -m unittest test_ui_functionality -v

echo "Testing comprehensive UI..."
python -m unittest test_comprehensive_ui -v

echo "All tests completed."