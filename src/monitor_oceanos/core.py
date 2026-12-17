"""Ocean buoy monitoring core.

Readings are supplied by the user (their own buoys, a spreadsheet export,
a harbour log...). Nothing is fetched from the network. Alerts use simple,
documented thresholds so every flag can be audited.
"""

# Thresholds (documented, deliberately conservative for a local tool)
TEMP_ANOMALY_WARN = 1.0     # degC above the buoy's seasonal baseline
TEMP_ANOMALY_ALERT = 2.0
PH_WARN = 7.95              # below: acidification watch
PH_ALERT = 7.80
WAVE_WARN = 2.5             # metres, significant wave height
WAVE_ALERT = 4.0
TIDE_WARN = 1.2             # metres above predicted tide
OXYGEN_WARN = 5.0           # mg/L dissolved oxygen, below: hypoxia watch


def _alert(code, severity, value):
    return {"code": code, "severity": severity, "value": value}


def assess_buoy(b):
    """Return status + alerts for one buoy reading dict."""
    alerts = []
    anomaly = round(b["tempC"] - b.get("tempBaselineC", b["tempC"]), 2)
    if anomaly >= TEMP_ANOMALY_ALERT:
        alerts.append(_alert("tempAnomaly", "alert", anomaly))
    elif anomaly >= TEMP_ANOMALY_WARN:
        alerts.append(_alert("tempAnomaly", "warn", anomaly))
    if b["ph"] < PH_ALERT:
        alerts.append(_alert("acidification", "alert", b["ph"]))
    elif b["ph"] < PH_WARN:
        alerts.append(_alert("acidification", "warn", b["ph"]))
    if b["waveM"] >= WAVE_ALERT:
        alerts.append(_alert("roughSea", "alert", b["waveM"]))
    elif b["waveM"] >= WAVE_WARN:
        alerts.append(_alert("roughSea", "warn", b["waveM"]))
    if b.get("tideAnomalyM", 0) >= TIDE_WARN:
        alerts.append(_alert("highTide", "warn", b["tideAnomalyM"]))
    if b.get("oxygenMgL", 99) < OXYGEN_WARN:
        alerts.append(_alert("lowOxygen", "warn", b["oxygenMgL"]))
    status = ("alert" if any(a["severity"] == "alert" for a in alerts)
              else "warn" if alerts else "ok")
    return {
        "name": b["name"], "lat": b.get("lat"), "lon": b.get("lon"),
        "tempC": b["tempC"], "tempAnomalyC": anomaly, "ph": b["ph"],
        "waveM": b["waveM"], "tideM": b.get("tideM"),
        "tideAnomalyM": b.get("tideAnomalyM", 0),
        "oxygenMgL": b.get("oxygenMgL"),
        "status": status, "alerts": alerts,
    }


def monitor(buoys):
    """Assess all buoys and summarise the network."""
    rows = [assess_buoy(b) for b in buoys]
    n = len(rows) or 1
    summary = {
        "buoys": len(rows),
        "ok": sum(1 for r in rows if r["status"] == "ok"),
        "warn": sum(1 for r in rows if r["status"] == "warn"),
        "alert": sum(1 for r in rows if r["status"] == "alert"),
        "meanTempC": round(sum(r["tempC"] for r in rows) / n, 2),
        "meanPh": round(sum(r["ph"] for r in rows) / n, 3),
        "maxWaveM": max((r["waveM"] for r in rows), default=0),
        "warmest": max(rows, key=lambda r: r["tempAnomalyC"])["name"] if rows else None,
    }
    return {"buoys": rows, "summary": summary}


DEMO_BUOYS = [
    {"name": "Boia Norte", "lat": -22.9, "lon": -42.0, "tempC": 27.8, "tempBaselineC": 25.6,
     "ph": 7.92, "waveM": 1.8, "tideM": 0.9, "tideAnomalyM": 0.3, "oxygenMgL": 6.4},
    {"name": "Boia do Canal", "lat": -23.4, "lon": -44.6, "tempC": 24.9, "tempBaselineC": 24.5,
     "ph": 8.08, "waveM": 0.7, "tideM": 0.6, "tideAnomalyM": 0.1, "oxygenMgL": 7.1},
    {"name": "Boia Oceânica", "lat": -25.1, "lon": -45.8, "tempC": 26.3, "tempBaselineC": 25.9,
     "ph": 7.76, "waveM": 4.6, "tideM": 1.4, "tideAnomalyM": 1.5, "oxygenMgL": 4.6},
    {"name": "Boia da Baía", "lat": -22.8, "lon": -43.2, "tempC": 25.7, "tempBaselineC": 25.1,
     "ph": 8.02, "waveM": 0.4, "tideM": 0.8, "tideAnomalyM": 0.2, "oxygenMgL": 6.9},
]

ALERT_TEXT_EN = {
    "tempAnomaly": "Sea temperature well above seasonal baseline",
    "acidification": "Low pH — acidification watch",
    "roughSea": "Rough sea — significant wave height high",
    "highTide": "Tide well above prediction",
    "lowOxygen": "Low dissolved oxygen — hypoxia watch",
}
