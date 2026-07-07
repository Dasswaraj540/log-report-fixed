# Access Log Report

Analyze the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object contains exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` is the number of non-empty request lines in `/app/access.log`.
4. `unique_ips` is the number of distinct client IP addresses in `/app/access.log`.
5. `top_path` is the request path that occurs most often in `/app/access.log`.