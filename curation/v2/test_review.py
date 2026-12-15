"""Run with python3 -B curation/v2/test_review.py. Pure unit tests, no writes."""
import unittest
from corpus import Unit, compile_part, validate, keyhash
from review import data, first, continuity


class Rules(unittest.TestCase):
    def setUp(self):
        self.k=("live/fiction.md",1,1)
        self.s="先看预算。感谢礼物。接着谈就业。"
        self.p=[Unit(self.k,"H",0,self.s)]
    def do(self,ops):
        return validate(dict(check=[1,"区分本人观点与谢礼"],ops=ops),self.p)
    def use(self,ops,old=(),split="train"):
        return list(compile_part(self.k,"H",self.s,self.do(ops),split,old,set()))
    def test_slicing(self):
        rows=self.use([[1,"skip","gift","感谢礼物"],[1,"solo","topic","接着谈"]])
        self.assertEqual([r["text"] for r in rows],["先看预算。","感谢礼物。","接着谈就业。"])
        self.assertEqual([bool(r["exclude"]) for r in rows],[False,True,False])
        self.assertTrue(rows[2]["solo"] and rows[2]["reset_before"])
        self.assertFalse(rows[0]["reset_before"])
        self.assertEqual("".join(self.s[r["start"]:r["end"]] for r in rows),self.s)
    def test_fail_closed(self):
        for ops in [[[2,"cut","switch"]],[[0,"hold","unclear"]],[[1,"cut","switch","。"]],
                    [[1,"fix","asr","不存在","有"]],[[1,"skip","topic"]],[[1,"fix","typo","就业","就业1"]],
                    [[1,"skip","gift"],[1,"cut","topic"]],[[1,"hold","privacy","http://hidden"]],
                    [[1,"fix","asr","先看","看看"],[1,"cut","switch","看预算"]]]:
            with self.assertRaises(ValueError):
                self.do(ops)
    def test_inheritance(self):
        for row in self.use([[1,"solo","topic","接着"]],["uncertain_inc_tail"]):
            self.assertIn("uncertain_inc_tail",row["exclude"])
        self.assertIn("incomplete_directory",self.use([],split="quarantine")[0]["exclude"])
    def test_roles(self):
        self.assertEqual(self.use([[1,"user","speaker"]])[0]["role"],"user")
        self.assertTrue(self.use([[1,"cut","switch"]])[0]["reset_before"])
        self.assertEqual(self.use([[1,"fix","typo","先看","先算"]])[0]["text"],self.s.replace("先看","先算"))
        self.p=[Unit(self.k,"P",0,self.s)]
        with self.assertRaises(ValueError):
            self.do([[1,"host","speaker"]])
    def test_continued(self):
        units=[self.p,[Unit(self.k,"H",len(self.s),"是吧。")]]
        queue={"q1":{"job":"x","page":"1"},"q2":{"job":"x","page":"2"}}
        seen={"q1":dict(check=[1,"独白继续跨页"],ops=[[1,"solo","topic","接着"]])}
        self.assertIn("solo",continuity("q2",queue,seen,units)[0])
        self.assertNotEqual(keyhash("x",1,self.p),keyhash("x",2,self.p))
    def test_plan(self):
        files,q=data(["A01"])
        self.assertEqual(first(q,{},"all"),"A01-0001")
        done={k:1 for k in list(q)[:3]}
        self.assertIsNone(first(q,done,"pilot"))
        self.assertEqual(first(q,done,"focus"),"A01-0004")
        self.assertTrue(all(r["agent"]=="A01" for f in files.values() for r in f))


if __name__=="__main__":
    unittest.main()
