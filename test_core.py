import copy,json,subprocess,sys,tempfile,unittest,shutil,os
from pathlib import Path
from core import audit
ROOT=Path(__file__).resolve().parent
EX=json.loads((ROOT/"example.json").read_text())
class AuditTests(unittest.TestCase):
    def test_deterministic_no_mutation(self):
        obj=copy.deepcopy(EX); result=audit(obj)
        self.assertEqual(obj,EX);self.assertEqual(result,audit(obj))
    def test_cli_json(self):
        p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(ROOT/"example.json")],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(p.stdout),audit(EX))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"invalid.json";path.write_text("[]")
            p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
    def test_flicker(self):
        self.assertEqual(audit(EX)["candidate_frames"],[1,2,3])
    def test_ramp(self):
        self.assertFalse(audit({"frames":[[10],[30],[50],[70]]})["needs_review"])
    def test_cut(self):
        self.assertFalse(audit({"frames":[[10],[10],[120],[120]]})["needs_review"])
    def test_spatial_reversal(self):
        self.assertFalse(audit({"frames":[[0,100],[150,150],[100,0]]})["needs_review"])
    def test_stable(self):
        self.assertFalse(audit({"frames":[[80]]*5})["needs_review"])

    def test_synthetic_media(self):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            if os.environ.get("UBD_REQUIRE_FFMPEG")=="1": self.fail("FFmpeg and FFprobe required")
            self.skipTest("external FFmpeg and FFprobe not installed")
        from fixtures import make_fixture
        with tempfile.TemporaryDirectory() as tmp:
            path=make_fixture(tmp,'flicker')
            args=[sys.executable,str(ROOT/"tool.py"),"--media",str(path)]
            pass
            p=subprocess.run(args,capture_output=True,text=True,timeout=90)
            self.assertEqual(p.returncode,0,p.stderr)
            result=json.loads(p.stdout)
            self.assertTrue(result["needs_review"])
            self.assertGreater(result["frame_count"],10)
