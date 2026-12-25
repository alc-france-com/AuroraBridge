# test_aurorabridge.py
"""
Tests for AuroraBridge module.
"""

import unittest
from aurorabridge import AuroraBridge

class TestAuroraBridge(unittest.TestCase):
    """Test cases for AuroraBridge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AuroraBridge()
        self.assertIsInstance(instance, AuroraBridge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AuroraBridge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
