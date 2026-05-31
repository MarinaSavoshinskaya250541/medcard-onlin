# -*- coding: utf-8 -*-
import json
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import backend.app as backend_app


class BackendSmokeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        backend_app.db = backend_app.Database(Path(cls.tmp.name) / "test.sqlite3")
        cls.server = backend_app.create_server("127.0.0.1", 0)
        cls.port = cls.server.server_address[1]
        import threading

        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)
        cls.tmp.cleanup()

    def request(self, method, path, payload=None, token=None):
        data = None if payload is None else json.dumps(payload).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        req = Request(f"http://127.0.0.1:{self.port}{path}", data=data, headers=headers, method=method)
        try:
            with urlopen(req, timeout=5) as response:
                return response.status, json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            return exc.code, json.loads(exc.read().decode("utf-8"))

    def login(self, email="patient@example.ru", role=None):
        payload = {"email": email, "password": "demo1234", "code": "0000"}
        if role:
            payload["role"] = role
        status, body = self.request("POST", "/api/auth/login", payload)
        self.assertEqual(status, 200, body)
        return body["data"]["token"]

    def test_health_and_login(self):
        status, body = self.request("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(body["data"]["status"], "ok")
        token = self.login()
        status, body = self.request("GET", "/api/auth/me", token=token)
        self.assertEqual(status, 200)
        self.assertEqual(body["data"]["role"], "patient")

    def test_patient_can_read_own_card(self):
        token = self.login()
        status, body = self.request("GET", "/api/patients/1/tests", token=token)
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(body["data"]), 1)

    def test_doctor_can_create_order(self):
        token = self.login("doctor@example.ru", "doctor")
        status, body = self.request(
            "POST",
            "/api/patients/1/orders",
            {"order_type": "Анализы", "title": "Контроль ферритина", "instruction": "Сдать утром"},
            token,
        )
        self.assertEqual(status, 200, body)
        self.assertIn("id", body["data"])

    def test_admin_can_read_traceability(self):
        token = self.login("admin@example.ru", "admin")
        status, body = self.request("GET", "/api/docs/traceability", token=token)
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(body["data"]), 1)


if __name__ == "__main__":
    unittest.main()
