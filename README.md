# GNSS-GUARD

**Simulation-first GNSS navigation-integrity monitoring**

GNSS-GUARD is a Python project for inspecting recorded GNSS data and flagging observations that warrant further review. The current implementation focuses on NMEA 0183 GGA parsing, consecutive-fix consistency checks, and deterministic synthetic scenarios.

> **Status:** Early-stage offline prototype. It does not process live RF signals, control a receiver, or establish that a detected anomaly is definitively spoofing.

## Problem

GNSS receivers can produce position and fix-quality observations that are inconsistent with expected movement. A lightweight monitoring pipeline can surface suspicious records for investigation. GNSS-GUARD explores this problem using recorded or generated data rather than live receiver integration.

## Current capabilities

- Parse and validate NMEA 0183 GGA sentences.
- Derive displacement and implied-speed features from consecutive fixes.
- Flag suspicious position jumps and poor fix-quality indicators.
- Generate deterministic nominal, position-jump, and poor-quality tracks.
- Export detection results to CSV.
- Run automated tests with pytest and GitHub Actions.

## Processing flow

~~~mermaid
flowchart LR
    A[Recorded NMEA data] --> B[Parse and validate GGA]
    C[Synthetic scenario] --> B
    B --> D[Extract position and fix features]
    D --> E[Consistency checks]
    E --> F[Flagged observations]
    F --> G[CSV report]
~~~

The current detector uses rule-based screening indicators. It is not a trained spoofing classifier and does not claim to distinguish every spoofing, multipath, receiver, or data-quality failure mode.

## Quick start

Python 3.10 or newer is recommended.

~~~bash
git clone https://github.com/monika14r-m/GNSS-GUARD.git
cd GNSS-GUARD
python -m venv .venv
~~~

Activate the environment:

~~~powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
~~~

~~~bash
# macOS / Linux
source .venv/bin/activate
~~~

Install and test:

~~~bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest -q
~~~

## Reproducible example

~~~bash
gnss-guard simulate --scenario position_jump --output data/generated/jump.csv
gnss-guard detect data/generated/jump.csv --output reports/detections.csv
~~~

Generated data is synthetic. It supports repeatable software testing and detector development, not claims about operational receiver performance.

## Repository structure

~~~text
GNSS-GUARD/
├── .github/workflows/   # Automated test workflow
├── data/                # Data instructions and local generated data
├── docs/                # Technical documentation
├── src/                 # Python package and CLI
├── tests/               # Automated tests
├── pyproject.toml       # Package and tool configuration
└── README.md
~~~

## Validation

Run the local suite with pytest -q. GitHub Actions runs automated tests on repository changes. Passing tests verify covered software behaviour; they are not field validation of spoofing detection.

## Limitations and responsible use

- The workflow is offline and simulation-first.
- It does not transmit, jam, spoof, or interfere with GNSS signals.
- Position-jump and fix-quality flags are screening indicators, not proof of malicious activity.
- Thresholds can produce false positives and false negatives.
- Real-world evaluation requires sourced receiver datasets, documented ground truth, and testing across receiver types and operating conditions.
- Do not use this prototype for operational, safety-critical, or navigation decisions.

## Roadmap

1. Expand tests for malformed, missing, and discontinuous observations.
2. Add documented datasets with provenance, licensing, and ground-truth definitions.
3. Evaluate thresholds using false-positive and false-negative analysis.
4. Compare rule-based screening with statistically justified baselines.
5. Consider receiver integration only after offline validation is mature.

## Contributing

Focused bug reports, reproducible test cases, and pull requests are welcome. Include input data, expected behaviour, observed behaviour, and reproduction steps.

## License

See LICENSE for terms governing use and distribution.
