# Signal Drift

Check a website or API endpoint and report latency, status, redirects, and JSON parseability.

```powershell
python -m pip install -e .
signal-drift https://example.com
signal-drift https://api.example.com/health --timeout 5 --json
```

Exit status is `0` for a successful HTTP response and `1` otherwise.
