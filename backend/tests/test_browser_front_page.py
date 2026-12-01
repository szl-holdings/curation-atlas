"""Verify the HTML and JSON root contracts using the suite CI discovers."""
from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app import app

BROWSER_ACCEPT = "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"


class BrowserFrontPageTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.addCleanup(self.client.close)

    def html_and_json(self):
        html = self.client.get("/", headers={"Accept": BROWSER_ACCEPT}).text
        response = self.client.get("/", headers={"Accept": "application/json"})
        return html, response.json()

    def test_browsers_get_responsive_html(self):
        response = self.client.get("/", headers={"Accept": BROWSER_ACCEPT})
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])
        self.assertIn('name="viewport"', response.text)
        self.assertIn("Curation Atlas", response.text)
        self.assertIn("nosniff", response.headers.get("x-content-type-options", ""))

    def test_api_clients_get_unchanged_json(self):
        response = self.client.get("/", headers={"Accept": "application/json"})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.headers["content-type"].startswith("application/json"))
        body = response.json()
        self.assertEqual(body["service"], "curation-atlas-api")
        self.assertEqual(body["role"], "HEADLESS_API")
        self.assertIn("/healthz", [item["path"] for item in body["entrypoints"]])

    def test_default_request_keeps_headless_contract(self):
        self.assertTrue(self.client.get("/").headers["content-type"].startswith("application/json"))

    def test_html_binding_matches_json_when_revision_unset(self):
        with patch.dict(os.environ):
            os.environ.pop("ATLAS_SOURCE_REVISION", None)
            html, body = self.html_and_json()
        self.assertEqual(body["sourceBinding"], "UNKNOWN")
        self.assertIn("UNKNOWN binding", html)
        self.assertNotIn("DECLARED binding", html)

    def test_html_binding_declared_when_revision_set(self):
        revision = "abc123" + "0" * 34
        with patch.dict(os.environ, {"ATLAS_SOURCE_REVISION": revision}):
            html, body = self.html_and_json()
        self.assertEqual(body["sourceBinding"], "DECLARED")
        self.assertIn("DECLARED binding", html)
        self.assertIn(revision, html)

    def test_html_never_claims_signed_receipt(self):
        html, _ = self.html_and_json()
        self.assertNotIn("signed receipt", html.lower())
        self.assertIn("UNSIGNED", html)
