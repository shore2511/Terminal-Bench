import json
import re
from collections import Counter
from pathlib import Path


def find_access_log() -> Path:
    candidates = [
        Path("/app/access.log"),
        Path("/workspace/environment/access.log"),
        Path("environment/access.log"),
        Path("access.log"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    raise FileNotFoundError("access.log not found")


def main() -> None:
    access_log = find_access_log()
    paths = Counter()
    clients = Counter()
    total = 0

    with access_log.open() as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            total += 1
            clients[line.split()[0]] += 1
            match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if match:
                paths[match.group(1)] += 1

    report = {
        "total_requests": total,
        "unique_clients": len(clients),
        "clients": clients.most_common(),
        "popular_pages": paths.most_common(),
        "top_path": paths.most_common(1)[0][0] if paths else None,
    }

    output_path = Path("/app/report.json")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except OSError:
        output_path = Path("report.json")
        output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"wrote {output_path}")


if __name__ == "__main__":
    main()
