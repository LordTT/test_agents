#!/usr/bin/env python3
"""Simple test runner to execute tests"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and run tests
import unittest
from test_agent import TestOpenHandsAgent
from test_web_api import TestWebAPI

if __name__ == '__main__':
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add agent tests
    suite.addTests(loader.loadTestsFromTestCase(TestOpenHandsAgent))
    
    # Add web API tests
    suite.addTests(loader.loadTestsFromTestCase(TestWebAPI))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Exit with appropriate code
    sys.exit(0 if result.wasSuccessful() else 1)