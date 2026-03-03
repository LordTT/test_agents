"""
Integration tests for UI functionality
"""

import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import threading
import subprocess
import sys
import os
from web_app import app
import json


class TestUIIntegration(unittest.TestCase):
    """Integration tests for UI functionality."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures before all tests in the class."""
        # Start the Flask app in a separate thread
        cls.app_thread = threading.Thread(target=cls._run_app, daemon=True)
        cls.app_thread.start()
        
        # Give the app time to start
        time.sleep(1)
        
        # Set up Selenium WebDriver
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in headless mode
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        try:
            cls.driver = webdriver.Chrome(options=chrome_options)
        except Exception as e:
            print(f"Could not initialize Chrome driver: {e}")
            cls.driver = None
            
    @classmethod
    def _run_app(cls):
        """Run the Flask app in a separate thread."""
        # Create a test app context
        with app.app_context():
            app.run(debug=False, port=5001, threaded=True)
    
    @classmethod
    def tearDownClass(cls):
        """Clean up after all tests in the class."""
        if hasattr(cls, 'driver') and cls.driver:
            cls.driver.quit()
            
    def setUp(self):
        """Set up test fixtures before each test method."""
        if self.driver:
            self.driver.get("http://localhost:5001")
            self.wait = WebDriverWait(self.driver, 10)
            
    def test_page_loads_correctly(self):
        """Test that the main page loads correctly."""
        if not self.driver:
            self.skipTest("WebDriver not available")
            
        # Check that the page title contains 'OpenHands SDK'
        self.assertIn("OpenHands SDK", self.driver.title)
        
        # Check that the main content elements are present
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h2")))
        self.assertIn("Agent Interface", self.driver.page_source)
        
    def test_agent_configuration_form(self):
        """Test that the agent configuration form works."""
        if not self.driver:
            self.skipTest("WebDriver not available")
            
        # Find the agent configuration form
        form = self.wait.until(
            EC.presence_of_element_located((By.ID, "agent-form"))
        )
        
        # Check that form elements are present
        name_input = self.driver.find_element(By.ID, "agent-name")
        model_select = self.driver.find_element(By.ID, "agent-model")
        submit_button = self.driver.find_element(By.CSS_SELECTOR, "#agent-form button[type='submit']")
        
        # Verify default values
        self.assertEqual(name_input.get_attribute("value"), "OpenHandsAgent")
        self.assertEqual(model_select.get_attribute("value"), "gpt-4")
        
    def test_task_execution_form(self):
        """Test that the task execution form works."""
        if not self.driver:
            self.skipTest("WebDriver not available")
            
        # Find the task execution form
        form = self.wait.until(
            EC.presence_of_element_located((By.ID, "task-form"))
        )
        
        # Check that form elements are present
        task_input = self.driver.find_element(By.ID, "task-input")
        submit_button = self.driver.find_element(By.CSS_SELECTOR, "#task-form button[type='submit']")
        
        # Verify placeholder text
        self.assertEqual(task_input.get_attribute("placeholder"), "Enter task to execute...")
        
    def test_result_output_display(self):
        """Test that results are displayed correctly."""
        if not self.driver:
            self.skipTest("WebDriver not available")
            
        # Check that result output section exists
        result_section = self.driver.find_element(By.ID, "result-output")
        self.assertIsNotNone(result_section)
        
        # Check that result pre element exists
        result_pre = self.driver.find_element(By.ID, "result-pre")
        self.assertIsNotNone(result_pre)


def run_tests():
    """Run the integration tests."""
    # Create a test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add tests to the suite
    suite.addTests(loader.loadTestsFromTestCase(TestUIIntegration))
    
    # Run the tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == '__main__':
    # Run the tests
    if len(sys.argv) > 1 and sys.argv[1] == '--run-integration':
        # Run integration tests
        run_tests()
    else:
        # Run unit tests instead
        unittest.main()