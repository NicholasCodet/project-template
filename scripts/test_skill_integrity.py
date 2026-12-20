import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


VERIFIER = Path(__file__).with_name('verify_skill_integrity.py').resolve()


class SkillIntegrityTest(unittest.TestCase):
    def test_detects_changed_added_and_missing_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bundle = root / '.agents/skills/example'
            bundle.mkdir(parents=True)
            file = bundle / 'SKILL.md'
            file.write_bytes(b'reviewed')
            registry = {'skills': [{'name': 'example', 'path': '.agents/skills/example',
                                    'integrity': {'SKILL.md': hashlib.sha256(b'reviewed').hexdigest()}}]}
            (root / '.agents/skills.json').write_text(json.dumps(registry), encoding='utf-8')

            def run():
                return subprocess.run([sys.executable, str(VERIFIER)], cwd=root, capture_output=True, text=True)

            self.assertEqual(run().returncode, 0)
            file.write_bytes(b'changed')
            result = run()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Modified file', result.stderr)
            file.write_bytes(b'reviewed')
            extra = bundle / 'extra'
            extra.write_bytes(b'extra')
            result = run()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Unexpected file', result.stderr)
            extra.unlink()
            file.unlink()
            result = run()
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Missing file', result.stderr)


if __name__ == '__main__':
    unittest.main()
