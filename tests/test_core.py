import contextlib, io, json, pathlib, sqlite3, tempfile, unittest
from sleepy_hollow import cli

class Core(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=pathlib.Path(self.temp.name)/"demo"
        with contextlib.redirect_stdout(io.StringIO()):cli.init(self.root,"Fictional Studio")
        self.db=sqlite3.connect(self.root/"ledger.sqlite3",isolation_level=None);self.db.row_factory=sqlite3.Row
    def tearDown(self):self.db.close();self.temp.cleanup()
    def transaction(self,fn,*args):
        with cli.transaction(self.db):return fn(self.db,*args)
    def task(self,risk="draft"):
        return self.transaction(cli.task_add,"Check booking handoff","builder","Receipt exists and no second booking",risk)
    def result(self,t):
        self.transaction(cli.claim,t["id"],"builder",10)
        path=self.root/"evidence"/"proof.md";path.write_text("Fictional test: one receipt, no live operations")
        return self.transaction(cli.finish,self.root,t["id"],"builder","evidence/proof.md","One simulated receipt")
    def test_init_and_safe_task(self):self.assertEqual(self.task()["status"],"ready")
    def test_no_approval_no_claim(self):
        t=self.task("external")
        with self.assertRaises(ValueError):self.transaction(cli.claim,t["id"],"builder",10)
    def test_approval_record(self):
        t=self.task("external");r=self.transaction(cli.approve,t["id"],"Human approves exact fictional action")
        self.assertEqual(r["status"],"ready");self.assertTrue(r["approved_at"])
    def test_wrong_owner(self):
        t=self.task()
        with self.assertRaises(ValueError):self.transaction(cli.claim,t["id"],"researcher",10)
    def test_double_claim(self):
        t=self.task();self.transaction(cli.claim,t["id"],"builder",10)
        with self.assertRaises(ValueError):self.transaction(cli.claim,t["id"],"builder",10)
    def test_finish_is_not_verified(self):self.assertEqual(self.result(self.task())["status"],"awaiting_review")
    def test_independent_review(self):
        t=self.result(self.task())
        with self.assertRaises(ValueError):self.transaction(cli.verify,self.root,t["id"],"builder","pass","same owner")
        r=self.transaction(cli.verify,self.root,t["id"],"reviewer","pass","Checked simulated provider readback")
        self.assertEqual(r["status"],"verified")
    def test_tampered_evidence(self):
        t=self.result(self.task());(self.root/"evidence"/"proof.md").write_text("edited")
        with self.assertRaises(ValueError):self.transaction(cli.verify,self.root,t["id"],"reviewer","pass","checked")
    def test_escape_evidence(self):
        t=self.task();self.transaction(cli.claim,t["id"],"builder",10)
        outside=pathlib.Path(self.temp.name)/"outside.md";outside.write_text("no")
        with self.assertRaises(ValueError):self.transaction(cli.finish,self.root,t["id"],"builder",str(outside),"wrong path")
    def test_recover_no_retry(self):
        t=self.task("external");self.transaction(cli.approve,t["id"],"Human approves fictional")
        self.transaction(cli.claim,t["id"],"builder",10);self.db.execute("UPDATE task SET lease_until=? WHERE id=?",("2000-01-01T00:00:00+00:00",t["id"]))
        r=self.transaction(cli.recover);self.assertEqual(r["held"],[t["id"]]);self.assertEqual(r["automatically_retried"],0)
        r=self.transaction(cli.resume,t["id"],"Checked no external effect");self.assertEqual(r["status"],"approval_required")
    def test_knowledge_private_default(self):
        self.transaction(cli.knowledge_add,"Private decision","Fictional internal appointment preference","Owner sample","2027-01-01","private","context")
        self.assertEqual(cli.search(self.db,"appointment",5,False),[])
        self.assertEqual(len(cli.search(self.db,"appointment",5,True)),1)
    def test_dataset_scopes(self):
        with self.assertRaises(ValueError):self.transaction(cli.knowledge_add,"Private","Fictional confidential","Owner","2027-01-01","private","training")
        tid=self.transaction(cli.knowledge_add,"Training case","A fictional task","Synthetic example","2027-01-01","shareable","training")["id"]
        self.transaction(cli.knowledge_add,"Evaluation case","Different example","Synthetic example","2027-01-01","shareable","evaluation")
        with self.assertRaises(ValueError):self.transaction(cli.dataset,self.root,"training",False)
        x=self.transaction(cli.dataset,self.root,"training",True);self.assertEqual(x["records"],1);self.assertEqual(json.loads(pathlib.Path(x["file"]).read_text())["id"],tid)
    def test_duplicate_dataset_example_held(self):
        self.transaction(cli.knowledge_add,"Training","Fictional example","Synthetic","2027-01-01","shareable","training")
        with self.assertRaises(ValueError):self.transaction(cli.knowledge_add,"Evaluation","  fictional  example ","Synthetic","2027-01-01","shareable","evaluation")
    def test_withdrawn_items_excluded(self):
        id=self.transaction(cli.knowledge_add,"Case","Fictional context","Synthetic","2027-01-01","shareable","training")["id"]
        self.db.execute("UPDATE knowledge SET status='withdrawn' WHERE id=?",(id,))
        self.assertEqual(self.transaction(cli.dataset,self.root,"training",True)["records"],0)
    def test_append_only_events(self):
        self.task()
        with self.assertRaises(sqlite3.IntegrityError):self.db.execute("DELETE FROM event")
    def test_session_overlap_and_separate_kinds(self):
        for actor,kind,start,end in [("learner","human","2027-01-01T10:00:00+00:00","2027-01-01T11:00:00+00:00"),("learner-phone","human","2027-01-01T10:30:00+00:00","2027-01-01T11:30:00+00:00"),("agent","agent","2027-01-01T10:00:00+00:00","2027-01-01T12:00:00+00:00")]:
            self.db.execute("INSERT INTO session VALUES(?,?,?,?,?)",(cli.uid(),actor,kind,start,end))
        s=cli.summary(self.db);self.assertEqual(s["sessions"]["human"]["union_seconds"],5400);self.assertEqual(s["sessions"]["agent"]["elapsed_seconds"],7200)
if __name__=="__main__":unittest.main()
