import subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class HandoffPolicyTests(unittest.TestCase):
 def test_handoff_and_execution_bridge_guards(self):
  p=subprocess.run([sys.executable,str(ROOT/'continuity'/'validate_handoff.py')],capture_output=True,text=True)
  self.assertEqual(p.returncode,0,p.stdout+p.stderr)
  self.assertIn("Handoff protocol audit passed.",p.stdout)
if __name__=="__main__": unittest.main()
