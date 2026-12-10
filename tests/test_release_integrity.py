import hashlib
import tempfile
import unittest
from pathlib import Path
from scripts.verify_release import verify

class ReleaseIntegrity(unittest.TestCase):
    def test_tamper_and_extra(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "plugins/aegis-audit/skill.md"
            p.parent.mkdir(parents=True)
            p.write_bytes(b"abc")
            m = root / "manifest"
            m.write_text(hashlib.sha256(b"abc").hexdigest()+"  plugins/aegis-audit/skill.md\n")
            self.assertEqual(verify(root,m),1)
            p.write_bytes(b"abc ")
            with self.assertRaises(ValueError):
                verify(root,m)
            p.write_bytes(b"abc")
            (p.parent/"extra").touch()
            with self.assertRaises(ValueError):
                verify(root,m)

if __name__ == "__main__":
    unittest.main()
