"""CLI: demo | monitor <file.json> | grafico [out.svg] | serve | --version"""
import json
import sys

from . import __version__
from .core import ALERT_TEXT_EN, DEMO_BUOYS, monitor
from .grafico import grafico_svg
from .server import serve


def _print(data):
    for r in data["buoys"]:
        print(f"{r['name']:<16} {r['tempC']:5.1f} °C (+{r['tempAnomalyC']:.1f})  "
              f"pH {r['ph']:.2f}  waves {r['waveM']:.1f} m  [{r['status']}]")
        for a in r["alerts"]:
            print(f"    - [{a['severity']}] {ALERT_TEXT_EN[a['code']]} ({a['value']})")
    s = data["summary"]
    print(f"network: {s['buoys']} buoys · {s['ok']} ok · {s['warn']} warn · "
          f"{s['alert']} alert · mean {s['meanTempC']} °C · mean pH {s['meanPh']} · "
          f"max waves {s['maxWaveM']} m")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    # --lang accepted; CLI text is English (primary), UI/READMEs cover EN/PT/ES.
    cleaned, skip = [], False
    for a in args:
        if skip:
            skip = False
        elif a == "--lang":
            skip = True
        else:
            cleaned.append(a)
    args = cleaned
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print(f"ara1010 {__version__}")
    elif cmd == "demo":
        print("ARA 1010 — Ocean Monitor · demo (fictional buoys, 2026-12-17)")
        _print(monitor(DEMO_BUOYS))
    elif cmd in ("monitor", "monitorar"):
        if len(args) < 2:
            print("usage: ara1010 monitor <file.json>", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as f:
            payload = json.load(f)
        _print(monitor(payload["buoys"]))
    elif cmd == "grafico":
        out = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(grafico_svg())
        print(f"wrote {out}")
    elif cmd == "serve":
        serve()
    else:
        print("commands: demo | monitor <file.json> | grafico [out.svg] | serve | --version",
              file=sys.stderr)
        return 2
    return 0
