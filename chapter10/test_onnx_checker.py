from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name('onnx-checker.py')


class CheckerArgumentTests(unittest.TestCase):
    def test_non_files_rejected_before_loading_onnx(self):
        with tempfile.TemporaryDirectory() as directory:
            for target in (Path(directory), Path(directory) / 'missing.onnx',
                           Path(directory) / ('x' * 1024 + '.onnx')):
                with self.subTest(target=target):
                    result = subprocess.run(
                        [sys.executable, '-S', str(SCRIPT), str(target)],
                        capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, 1)
                    self.assertIn(str(target), result.stderr)
                    self.assertNotIn('Traceback', result.stderr)
