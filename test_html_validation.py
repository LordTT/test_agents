"""
Tests for HTML file validation
"""

import unittest
import os


class TestHTMLValidation(unittest.TestCase):
    """Test cases for HTML file validation."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.html_file_path = 'index.html'
        self.assertTrue(os.path.exists(self.html_file_path), "index.html file should exist")
        
    def test_html_file_exists(self):
        """Test that index.html file exists."""
        self.assertTrue(os.path.exists(self.html_file_path))
        
    def test_html_has_proper_doctype(self):
        """Test that HTML file has proper HTML5 DOCTYPE."""
        with open(self.html_file_path, 'r') as f:
            content = f.read()
        self.assertIn('<!DOCTYPE html>', content)
        
    def test_html_has_correct_structure(self):
        """Test that HTML file has proper structure with html, head, and body tags."""
        with open(self.html_file_path, 'r') as f:
            content = f.read()
            
        self.assertIn('<html', content)
        self.assertIn('<head', content)
        self.assertIn('<body', content)
        
    def test_html_contains_hello_world_text(self):
        """Test that HTML file contains 'hello_world' text."""
        with open(self.html_file_path, 'r') as f:
            content = f.read()
            
        self.assertIn('hello_world', content)
        
    def test_html_uses_flexbox_centering(self):
        """Test that HTML file uses flexbox for centering."""
        with open(self.html_file_path, 'r') as f:
            content = f.read()
            
        # Check for flexbox CSS properties
        self.assertIn('display: flex', content)
        self.assertIn('justify-content: center', content)
        self.assertIn('align-items: center', content)
        
    def test_html_has_required_css(self):
        """Test that HTML file has required CSS for centering."""
        with open(self.html_file_path, 'r') as f:
            content = f.read()
            
        # Check for CSS style block
        self.assertIn('<style>', content)
        self.assertIn('</style>', content)


if __name__ == '__main__':
    unittest.main()