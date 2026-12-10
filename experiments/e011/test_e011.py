import unittest
from e011 import payoff, equilibria, verify, gate
class E011Tests(unittest.TestCase):
    def test_all_invariants(self): self.assertTrue(all(verify().values()))
    def test_contract_externality(self): self.assertEqual(payoff(("EXTRACT","PRESERVE"),"CONTRACT",{"transfer":"3"})[2],-4)
    def test_capture_breaks_preserve(self): self.assertNotIn(("PRESERVE","PRESERVE"),{tuple(x["profile"]) for x in equilibria("CAPTURED_MEDIATION",{"detection":"1","sanction":"3","capture":"3/4"})})
    def test_unknown_scope(self): self.assertEqual(gate(payoff(("PRESERVE","PRESERVE")),scope=False),"UNRESOLVED")
if __name__=="__main__": unittest.main()
