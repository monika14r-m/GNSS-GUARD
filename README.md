# GNSS-GUARD

Simulation-first GNSS navigation-integrity monitoring and spoofing-detection research.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
gnss-guard simulate --scenario position_jump --output data/generated/jump.csv
gnss-guard detect data/generated/jump.csv --output reports/detections.csv
```

## Scope
- Validate and parse NMEA 0183 GGA sentences.
- Derive displacement and implied-speed features from consecutive fixes.
- Flag suspicious jumps and poor fix-quality indicators.
- Generate deterministic synthetic nominal, position-jump and poor-quality tracks.

This is an offline, recorded-data/simulation project. It does not transmit RF signals or interfere with real GNSS receivers. Threshold flags are screening indicators, not proof of spoofing.
