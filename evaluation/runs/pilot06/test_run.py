"""Offline tests. No provider requests or persistent trial data."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import run

BASE={"2713":"66629307095b19d08041186fb70003e09565ea1dd7fbeca81fde12712029b265","2714":"8c53589b9b649e8e153159ead54c65190dcb141457f9b8f55e70d40519208835","3513":"bb322ce1a01f723a0bf15d8bcc5d1645f51a80320ba051d3e475eaaf91b75349","3514":"45c3a2234a908d3e07eaefdb5c00831fca9bb129cce52ab27937d5dfd0b84760"}
class TestPilot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        self.env = {"JUBENSHA_BASE_URL":"https://ws-fixture."+run.HOST+"/compatible-mode/v1","JUBENSHA_API_KEY":"fixture-only"}
        self.pack = run.packets()
        storage = patch.object(run.r,"LOCAL",self.path)
        net = patch.object(run.r,"connection")
        storage.start()
        self.addCleanup(storage.stop)
        self.conn = net.start().return_value
        self.addCleanup(net.stop)
        self.response = self.conn.getresponse.return_value
        self.response.status = 200

    def fixture(self,size,reason):
        self.response.read.return_value = run.DUMP(dict(model=run.MODELS[size][0],
            choices=[dict(finish_reason=reason,message=dict(content="Fixture only"))]))

    def test_paired(self):
        for size in run.MODELS:
            self.fixture(size,"length" if size=="27" else "stop")
            run.live(size,self.pack,self.env)
            run.live(size,self.pack,self.env)
        self.assertEqual(self.conn.request.call_count,8)
        for row in json.loads(run.manifest(self.pack)):
            case, arm, size = row["case"],row["arm"][-1],row["trial"][:2]
            d=self.path/"runs"/("pilot06-"+size+"-"+arm)/case
            self.assertEqual(run.r.sha((d/"request.json").read_bytes()),row["request_sha256"])
            self.assertEqual(json.loads((d/"record.json").read_bytes())["status"],"review" if size=="27" else "returned")
            if arm=="1":
                self.assertEqual(BASE[row["trial"]],row["request_sha256"])
            for p in d.parent.rglob("*"):
                if p.is_file():
                    self.assertNotIn(b"fixture-only",p.read_bytes())

    def test_error_blocks_resume(self):
        self.response.status=403
        with self.assertRaises(ValueError):
            run.live("27",self.pack,self.env)
        with self.assertRaises(ValueError):
            run.live("27",self.pack,self.env)
        self.assertEqual(self.conn.request.call_count,1)

    def test_unauthorized(self):
        self.response.status=401
        for _ in range(2):
            with self.assertRaises(ValueError):
                run.live("27",self.pack,self.env)
        self.assertEqual(self.conn.request.call_count,1)

    def test_wrong_model(self):
        self.fixture("35","stop")
        with self.assertRaises(ValueError):
            run.live("27",self.pack,self.env)
        self.assertEqual(self.conn.request.call_count,1)

    def test_destination(self):
        self.env["JUBENSHA_BASE_URL"]="https://example.invalid/v1"
        with self.assertRaises(ValueError):
            run.live("35",self.pack,self.env)
        self.conn.request.assert_not_called()

if __name__=="__main__":
    unittest.main()
