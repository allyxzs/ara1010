"""Deterministic SVG chart of the demo buoy network."""
from .core import DEMO_BUOYS, monitor

COLORS = {"ok": "#2dd4bf", "warn": "#fbbf24", "alert": "#fb7185"}


def grafico_svg():
    data = monitor(DEMO_BUOYS)
    rows = data["buoys"]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" font-family="sans-serif">',
        '<rect width="880" height="460" fill="#050d18"/>',
        '<text x="40" y="44" font-size="24" font-weight="bold" fill="#e0f2fe">'
        'ARA 1010 — Ocean buoy panel (demo)</text>',
        '<text x="40" y="72" font-size="14" fill="#94a3b8">'
        'temperature anomaly (cyan) · wave height (blue) · status dot</text>',
    ]
    for i, r in enumerate(rows):
        y = 116 + i * 82
        c = COLORS[r["status"]]
        parts.append(f'<circle cx="56" cy="{y + 8}" r="9" fill="{c}"/>')
        parts.append(f'<text x="78" y="{y + 14}" font-size="17" fill="#e0f2fe">{r["name"]}</text>')
        parts.append(f'<text x="78" y="{y + 38}" font-size="13" fill="#94a3b8">'
                     f'{r["tempC"]} °C · pH {r["ph"]} · {r["status"]}</text>')
        aw = max(0.0, r["tempAnomalyC"]) * 90
        parts.append(f'<rect x="330" y="{y - 6}" width="{aw:.1f}" height="18" rx="6" fill="#22d3ee"/>')
        parts.append(f'<text x="{338 + aw:.1f}" y="{y + 8}" font-size="13" fill="#a5f3fc">'
                     f'+{r["tempAnomalyC"]} °C</text>')
        ww = r["waveM"] * 62
        parts.append(f'<rect x="330" y="{y + 20}" width="{ww:.1f}" height="18" rx="6" fill="#38bdf8"/>')
        parts.append(f'<text x="{338 + ww:.1f}" y="{y + 34}" font-size="13" fill="#bae6fd">'
                     f'{r["waveM"]} m waves</text>')
    s = data["summary"]
    parts.append(f'<text x="40" y="442" font-size="14" fill="#94a3b8">'
                 f'{s["buoys"]} buoys · {s["ok"]} ok · {s["warn"]} warn · {s["alert"]} alert · '
                 f'mean pH {s["meanPh"]} · max waves {s["maxWaveM"]} m</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
