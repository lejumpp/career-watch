import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import requests

import career_watch as jw

CFG = {"keywords": ["developer"], "companies": [{"name": "A", "url": "https://a.test/jobs"}]}
HTML = '<a href="/1">Software Developer</a>'


class AlertDelivery(unittest.TestCase):
    def test_jobs_are_remembered_only_after_an_alert_is_delivered(self):
        with tempfile.TemporaryDirectory() as d:
            seen = Path(d) / "seen.json"
            rejected = requests.Response()
            rejected.status_code = 429
            accepted = requests.Response()
            accepted.status_code = 200
            with patch.object(jw, "SEEN_FILE", seen), patch.object(jw, "log"), \
                 patch.object(jw, "load_config", return_value=CFG), \
                 patch.object(jw, "fetch_html", return_value=HTML), \
                 patch.dict("os.environ", {"NTFY_TOPIC": "t"}, clear=True):
                with patch.object(jw.requests, "post", return_value=rejected):
                    self.assertFalse(jw.run_check())
                self.assertFalse(seen.exists())
                with patch.object(jw.requests, "post", return_value=accepted):
                    self.assertTrue(jw.run_check())
                self.assertIn("Software Developer", seen.read_text())


if __name__ == "__main__":
    unittest.main()
