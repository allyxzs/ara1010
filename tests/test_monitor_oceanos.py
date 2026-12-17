import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from monitor_oceanos.core import DEMO_BUOYS, assess_buoy, monitor
from monitor_oceanos.grafico import grafico_svg
from monitor_oceanos.server import PORTA, Handler
from monitor_oceanos.web import PAGINA_HTML

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_summary(self):
        data = monitor(DEMO_BUOYS)
        self.assertEqual(data["summary"]["buoys"], 4)
        self.assertEqual(data["summary"]["alert"], 2)
        self.assertEqual(data["summary"]["ok"], 2)
        self.assertEqual(data["summary"]["warmest"], "Boia Norte")

    def test_thresholds(self):
        calm = assess_buoy({"name": "x", "tempC": 25.0, "tempBaselineC": 25.0,
                            "ph": 8.1, "waveM": 0.5})
        self.assertEqual(calm["status"], "ok")
        rough = assess_buoy({"name": "y", "tempC": 28.5, "tempBaselineC": 25.0,
                             "ph": 7.7, "waveM": 5.0})
        self.assertEqual(rough["status"], "alert")
        codes = {a["code"] for a in rough["alerts"]}
        self.assertEqual(codes, {"tempAnomaly", "acidification", "roughSea"})

    def test_grafico_deterministic(self):
        svg = grafico_svg()
        self.assertTrue(svg.startswith("<svg"))
        self.assertEqual(svg, grafico_svg())
        self.assertIn("Boia Oceânica", svg)


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def test_health_demo_monitor(self):
        self.assertEqual(PORTA, 10100)
        with urllib.request.urlopen(self.base + "/api/health") as r:
            self.assertEqual(json.load(r), {"ok": True, "agente": "ara1010", "porta": 10100})
        with urllib.request.urlopen(self.base + "/api/demo") as r:
            self.assertEqual(json.load(r)["summary"]["buoys"], 4)
        req = urllib.request.Request(
            self.base + "/api/monitor",
            data=json.dumps({"buoys": DEMO_BUOYS[:1]}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.load(r)["buoys"][0]["name"], "Boia Norte")


class TrilingualTest(unittest.TestCase):
    def test_dictionary_keys_identical(self):
        sets = {}
        for lang in ("en", "pt", "es"):
            start = PAGINA_HTML.index(f'"{lang}":{{')
            block = PAGINA_HTML[start:PAGINA_HTML.index("}", start)]
            sets[lang] = set(re.findall(r'"([a-zA-Z]+)":', block)) - {lang}
        self.assertEqual(sets["en"], sets["pt"])
        self.assertEqual(sets["en"], sets["es"])
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "localStorage", "ara1010-lang"):
            self.assertIn(want, PAGINA_HTML)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text, f"{name} missing {link}")


if __name__ == "__main__":
    unittest.main()
