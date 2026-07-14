import json
import re
from collections import Counter

paths = Counter()
clients = Counter()
total = 0

with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        total += 1

        ip = line.split()[0]
        clients[ip] += 1

        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

report = {
    "total_requests": total,
    "clients": list(clients.keys()),
    "popular_pages": [path for path, _ in paths.most_common()],
}

with open("/app/report.json", "w") as out:
    json.dump(report, out, indent=2)

print("wrote /app/report.json")