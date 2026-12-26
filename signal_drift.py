import argparse
import json
import time
import urllib.error
import urllib.request


def check_url(url: str, timeout: float) -> dict:
    started = time.perf_counter()
    request = urllib.request.Request(url, headers={"User-Agent": "Signal-Drift/0.1"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read()
            elapsed = round((time.perf_counter() - started) * 1000, 1)
            result = {
                "url": url,
                "final_url": response.geturl(),
                "status": response.status,
                "latency_ms": elapsed,
                "body_bytes": len(body),
                "json": False,
            }
            try:
                json.loads(body)
                result["json"] = True
            except (json.JSONDecodeError, UnicodeDecodeError):
                pass
            result["ok"] = 200 <= response.status < 400
            return result
    except urllib.error.HTTPError as exc:
        elapsed = round((time.perf_counter() - started) * 1000, 1)
        return {"url": url, "status": exc.code, "latency_ms": elapsed, "error": exc.reason, "ok": False}
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        elapsed = round((time.perf_counter() - started) * 1000, 1)
        return {"url": url, "status": None, "latency_ms": elapsed, "error": str(exc), "ok": False}


def main() -> int:
    parser = argparse.ArgumentParser(description="Check endpoint health")
    parser.add_argument("url")
    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("timeout must be positive")
    result = check_url(args.url, args.timeout)
    if args.json_output:
        print(json.dumps(result, indent=2))
    elif result["ok"]:
        print(f"UP  {result['status']}  {result['latency_ms']} ms  {result['url']}")
    else:
        print(f"DOWN  {result['status'] or 'error'}  {result['latency_ms']} ms  {result.get('error', '')}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
