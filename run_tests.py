#!/usr/bin/env python3
"""
Test runner script for OpenHands SDK tests
"""

import subprocess
import sys
import os

def run_unit_tests():
    """Run unit tests."""
    print("Running unit tests...")
    result = subprocess.run([
        sys.executable, '-m', 'unittest', 'test_agent.py', 
        '-v'
    ], capture_output=True, text=True)
    
    print("=== UNIT TESTS ===")
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    print(f"Return code: {result.returncode}")
    return result.returncode == 0

def run_web_api_tests():
    """Run web API tests."""
    print("Running web API tests...")
    result = subprocess.run([
        sys.executable, '-m', 'unittest', 'test_web_api.py', 
        '-v'
    ], capture_output=True, text=True)
    
    print("=== WEB API TESTS ===")
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    print(f"Return code: {result.returncode}")
    return result.returncode == 0

def run_all_tests():
    """Run all tests."""
    print("Running all tests...\n")
    
    success = True
    
    # Run unit tests
    if not run_unit_tests():
        success = False
        
    print("\n" + "="*50 + "\n")
    
    # Run web API tests  
    if not run_web_api_tests():
        success = False
    
    print("\n" + "="*50)
    if success:
        print("All tests passed!")
        return 0
    else:
        print("Some tests failed!")
        return 1

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        exit(run_all_tests())
    else:
        # Default to running just the core agent tests
        exit(run_unit_tests())