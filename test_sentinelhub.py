# test_sentinelhub.py
"""
Tests for SentinelHub module.
"""

import unittest
from sentinelhub import SentinelHub

class TestSentinelHub(unittest.TestCase):
    """Test cases for SentinelHub class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SentinelHub()
        self.assertIsInstance(instance, SentinelHub)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SentinelHub()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
