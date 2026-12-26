import json
import unittest
from signal_drift import check_url


class SignalDriftTests(unittest.TestCase):
    def test_invalid_url_returns_failed_result(self) -> None:
        result = check_url("http://127.0.0.1:1", 0.1)
        self.assertFalse(result["ok"])
        self.assertIsNone(result["status"])


if __name__ == "__main__":
    unittest.main()
