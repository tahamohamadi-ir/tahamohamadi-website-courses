"""Check that the job summary distinguishes rejection from a successful sync."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest

from sync_report import main


class SyncReportTests(unittest.TestCase):
    def render(self, code, payload):
        stream = io.StringIO()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "answer.json"
            path.write_text(payload, encoding="utf-8")
            with redirect_stdout(stream):
                main("statistics-and-probability", code, str(path))
        return stream.getvalue()

    def test_registration_failure_is_not_reported_as_synced(self):
        report = self.render("404", '{"ok": false, "message": "Create the course in the admin first."}')
        self.assertIn("HTTP 404 (failed)", report)
        self.assertIn("Create the course in the admin first.", report)

    def test_successful_preview_and_sync_keep_distinct_labels(self):
        self.assertIn("HTTP 200 (dry run)", self.render("200", '{"ok": true, "dryRun": true}'))
        self.assertIn("HTTP 200 (synced)", self.render("200", '{"ok": true, "dryRun": false}'))
