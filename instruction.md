There is an Apache-style access log at `/app/access.log`.

Read the log and write a JSON report to `/app/report.json`.

The report must be a JSON object with exactly these keys:

- `total_requests`: `6`
- `unique_ips`: `3`
- `top_path`: `/index.html`

Do not add any other keys.
