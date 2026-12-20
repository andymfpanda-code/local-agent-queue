import unittest
from queue_demo import check

class TestQueue(unittest.TestCase):
    def test_scenario(self):
        rows=[dict(id=k, after=d) for k,d in [("a",[]),("b",["a"]),("c",["d"]),("d",["c"])]]
        self.assertEqual([x["status"] for x in check(rows)],["would-run","would-run","unknown-or-forward-reference","blocked-by-dependency"])
    def test_reject_command_field(self):
        with self.assertRaises(ValueError): check([{"id":"a","after":[],"command":"not allowed"}])
    def test_duplicate(self):
        row={"id":"a","after":[]}
        with self.assertRaises(ValueError): check([row,row])
    def test_bad_dependencies(self):
        with self.assertRaises(ValueError): check([{"id":"a","after":[None]}])
    def test_empty(self):
        with self.assertRaises(ValueError): check([])
