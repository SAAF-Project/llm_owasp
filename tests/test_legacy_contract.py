"""Narrow regression evidence for preserved author work; no live runtime assurance."""
import contextlib
import inspect
import io
from pathlib import Path
import socket
import sys
import tempfile
import types
import unittest
from unittest import mock

# These tests need no SDK installation and must never construct a provider.
def forbidden(*args, **kwargs):
    raise AssertionError("No provider/network calls in synthetic legacy tests")
sys.modules["anthropic"] = types.SimpleNamespace(Anthropic=forbidden)
from owasp_llm_audit import auditor, cli, controls


class LegacyContract(unittest.TestCase):
    def setUp(self):
        self.addCleanup(mock.patch.stopall)
        mock.patch.object(socket.socket, 'connect', forbidden).start()

    def test_single_control_preview_is_explicit_and_selected(self):
        result = auditor.run_audit('Synthetic description', dry_run=True, control_id='llm01')
        self.assertTrue(result.startswith('# SYNTHETIC PREVIEW'))
        self.assertIn('| LLM01 |', result)
        self.assertNotIn('| LLM02 |', result)
        self.assertEqual(10, len(auditor.DRY_RUN_RESULT['controls']))

    def test_full_preview_retains_all_original_control_rows(self):
        result = auditor.run_audit('Synthetic description', dry_run=True)
        self.assertTrue(result.startswith('# SYNTHETIC PREVIEW'))
        for row in controls.load_control_ids():
            self.assertIn('| ' + row['id'] + ' |', result)

    def test_control_prefixes_and_invalid_types_are_rejected(self):
        for cid in ('LLM', 'LLM0', 'LLM1', 'LLM11', '', [], True):
            with self.subTest(control=cid), self.assertRaises(ValueError):
                controls.load_controls(control_id=cid)

    def test_valid_control_definitions_are_individually_selected(self):
        for row in controls.load_control_ids():
            content = controls.load_controls(control_id=row['id'].lower())
            filename = next(x for x in controls.CONTROL_FILES if x.split('_')[0] == row['id'])
            self.assertEqual((controls.DOCS_DIR / filename).read_text(), content)

    def test_original_default_model_is_preserved(self):
        self.assertEqual('claude-sonnet-4-20250514', inspect.signature(auditor.run_audit).parameters['model'].default)

    def test_cli_stdin_preview_returns_nonzero_without_assessment(self):
        out = io.StringIO()
        with mock.patch.object(sys, 'argv', ['owasp-llm-audit', '-', '--control', 'LLM01', '--dry-run']), \
                mock.patch.object(sys, 'stdin', io.StringIO('Synthetic description')), contextlib.redirect_stdout(out):
            self.assertEqual(3, cli.main())
        self.assertIn('SYNTHETIC PREVIEW', out.getvalue())
        self.assertNotIn('| LLM02 |', out.getvalue())

    def test_existing_report_is_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'report.md'
            path.write_text('Original evidence')
            with self.assertRaises(FileExistsError):
                auditor.run_audit('Synthetic', output_path=str(path), dry_run=True)
            self.assertEqual('Original evidence', path.read_text())


if __name__ == '__main__':
    unittest.main()
