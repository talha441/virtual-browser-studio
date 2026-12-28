import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from virtualbrowser import build_command
class T(unittest.TestCase):
 def test_pixel(self):self.assertTrue(any('Pixel 8' in c for c in build_command(device='pixel')))
 def test_profile(self):self.assertTrue(any('virtual-browser-studio' in c for c in build_command(profile='bank')))
if __name__=='__main__':unittest.main()
