import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ("sa-deploy.yaml", "nr-gnb.yaml", "nr-ue.yaml")


def main():
    parser = argparse.ArgumentParser(description="Check pinned upstream 5G Compose manifests without starting containers.")
    parser.add_argument("--upstream", type=Path, required=True, help="Local checkout of docker_open5gs")
    parser.add_argument("--output", type=Path, help="Optional path for the preflight JSON report")
    args = parser.parse_args()
    source = args.upstream.resolve(strict=True)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=source, text=True).strip()
    expected = (ROOT / "UPSTREAM_REVISION").read_text(encoding="utf-8-sig").strip()
    if commit != expected:
        raise SystemExit(f"Expected upstream commit {expected}, found {commit}.")

    version = subprocess.check_output(["docker", "compose", "version"], text=True).strip()
    checks = []
    for name in MANIFESTS:
        subprocess.run(["docker", "compose", "--env-file", ".env", "-f", name, "config", "--quiet"], cwd=source, check=True)
        checks.append({"manifest": name, "check": "compose config --quiet", "result": "pass"})
        print(f"{name}: config pass", flush=True)

    if args.output:
        report = {
            "checked_utc": datetime.now(timezone.utc).isoformat(),
            "upstream_commit": commit,
            "compose_version": version,
            "checks": checks,
            "deployment_started": False,
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
