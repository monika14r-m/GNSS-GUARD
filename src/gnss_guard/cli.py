import argparse
import csv
from pathlib import Path
from .detector import detect_anomalies
from .io import load_fixes
from .simulator import generate_track

def main():
    parser = argparse.ArgumentParser(prog="gnss-guard")
    sub = parser.add_subparsers(dest="command", required=True)
    sim = sub.add_parser("simulate", help="Generate a synthetic GNSS track.")
    sim.add_argument("--scenario", choices=["nominal", "position_jump", "poor_quality"], required=True)
    sim.add_argument("--output", required=True)
    sim.add_argument("--points", type=int, default=60)
    det = sub.add_parser("detect", help="Run integrity checks on a CSV track.")
    det.add_argument("input")
    det.add_argument("--output", required=True)
    args = parser.parse_args()
    if args.command == "simulate":
        print(f"Wrote {generate_track(args.scenario, args.output, args.points)}")
        return
    detections = detect_anomalies(load_fixes(args.input))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "timestamp", "flagged", "reasons", "derived_speed_mps", "quality_ok"
        ])
        writer.writeheader()
        for d in detections:
            writer.writerow({
                "timestamp": d.timestamp.isoformat(), "flagged": d.flagged,
                "reasons": "|".join(d.reasons), "derived_speed_mps": d.derived_speed_mps,
                "quality_ok": d.quality_ok,
            })
    print(f"Processed {len(detections)} fixes; flagged {sum(d.flagged for d in detections)}.")

if __name__ == "__main__":
    main()
