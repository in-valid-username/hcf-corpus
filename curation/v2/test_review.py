"""Run with python3 -B curation/v2/test_review.py. Pure unit tests, no writes."""
import unittest
from corpus import Unit, compile_part, validate, keyhash, require_branch
from ready import assemble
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
        rows=self.use([[1,"aside","gift","感谢礼物","接着谈"],[1,"solo","topic","接着谈"]])
        self.assertEqual([r["text"] for r in rows],["先看预算。","感谢礼物。","接着谈就业。"])
        self.assertEqual([bool(r["exclude"]) for r in rows],[False,False,False])
        self.assertEqual(rows[1]["mark"],"aside")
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
        self.assertEqual(q[first(q,{},"all")]["page"],"1")
        done={k:1 for k in list(q)[:3]}
        self.assertIsNone(first(q,done,"pilot"))
        self.assertEqual(first(q,done,"focus"),"A01-0004")
        self.assertTrue(all(r["agent"]=="A01" for f in files.values() for r in f))

    def dialogue(self,turns):
        rows=[]
        for n,(role,s,ops) in enumerate(turns,1):
            k=(self.k[0],n,1)
            u=[Unit(k,role,0,s)]
            actions=validate(dict(check=[1,"模拟语料复核"],ops=ops),u)
            rows.extend(compile_part(k,role,s,actions,"train",[],set()))
        return assemble(dict(source=self.k[0],split="train"),rows)

    def test_triggered_thanks(self):
        s="感谢感谢感谢，谢谢老板！"
        result=self.dialogue([("U","我刚送了礼物。",[]),("H",s,[[1,"gift","reply"]])])
        self.assertEqual(len(result),1)
        self.assertEqual(result[0]["gift_reply_turns"],[1])
        self.assertEqual(result[0]["messages"][1]["content"],s)
        with self.assertRaises(ValueError):
            self.dialogue([("H",s,[[1,"gift","reply"]])])
        with self.assertRaises(ValueError):
            self.do([[1,"skip","gift"]])

    def test_mixed_same_caller(self):
        turns=[("U","讨论一下？",[]),("H","好的。怎么选呢？看预算。",[
               [1,"user","speaker","怎么选"],[1,"resume","original","看预算"]])]
        result=self.dialogue(turns)
        self.assertEqual(len(result),1)
        self.assertEqual([m["content"] for m in result[0]["messages"]],
                         ["讨论一下？","好的。","怎么选呢？","看预算。"])
        turns[1][2][0][2]="switch"
        self.assertEqual(len(self.dialogue(turns)),2)

    def test_interjection(self):
        result=self.dialogue([("U","预算呢？",[]),("H",self.s,[[1,"aside","gift","感谢礼物","接着谈"]]),
                              ("U","另一个问题。",[]),("H","继续。",[])])
        self.assertEqual([r["kind"] for r in result],["chat","gift_event"])
        self.assertEqual(result[0]["messages"][1]["content"],"先看预算。接着谈就业。")
        self.assertEqual(len(result[0]["messages"]),4)
        self.assertEqual(result[1]["text"],"感谢礼物。")
        self.assertNotIn("messages",result[1])

    def test_switch_and_aside(self):
        result=self.dialogue([("U","租房？",[]),("H","先看收入。",[]),
                              ("H","感谢感谢。",[[1,"aside","gift"]]),
                              ("H","再看开支。",[]),("U","你好。",[[1,"cut","switch"]]),
                              ("H","你讲。",[])])
        self.assertEqual([r["id"] for r in result],["fiction__call_0001","fiction__gift_0001","fiction__call_0002"])
        self.assertEqual(result[0]["messages"][1]["content"],"先看收入。再看开支。")
        self.assertEqual(result[2]["messages"][0]["content"],"你好。")

    def test_no_false_gift(self):
        r=self.dialogue([("U","假如我给人打赏呢？",[]),("H","先看你的工做收入。",[[1,"fix","typo","工做","工作"]])])
        self.assertEqual(r[0]["gift_reply_turns"],[])
        self.assertEqual(r[0]["messages"][1]["content"],"先看你的工作收入。")
        with self.assertRaises(ValueError):
            self.do([[1,"aside","gift","接着","先看"]])
        with self.assertRaises(ValueError):
            self.do([[1,"aside","gift","感谢"],[1,"aside","equipment","接着"]])

    def test_natural_repetition(self):
        self.s="谢谢"*17
        self.p=[Unit(self.k,"H",0,self.s)]
        rows=self.use([[1,"keep","repeat"]],["long_repetition","possible_identifier"])
        self.assertEqual(rows[0]["text"],self.s)
        self.assertEqual(rows[0]["exclude"],["possible_identifier"])

    def test_bounded_continuation(self):
        s="先看预算。感谢礼物。接着谈就业。"
        a=validate(dict(check=[1,"仅抽出插播"],ops=[[1,"aside","gift"]]),
                   [Unit(self.k,"H",5,"感谢礼物。")])
        out=list(compile_part(self.k,"H",s,a,"train",[],set()))
        self.assertEqual([r["mark"] for r in out],["","aside",""])
        self.assertEqual(out[-1]["text"],"接着谈就业。")
        self.assertFalse(out[-1]["reset_before"])


if __name__=="__main__":
    unittest.main()
