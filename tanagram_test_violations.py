"""
TANAGRAM TEST FILE - INTENTIONAL VIOLATIONS

This file deliberately violates coding rules from TANAGRAM_RULES.md
for the purpose of testing Tanagram's rule enforcement.

Delete this file or fix the violations before merging to main.

Violations included:
  - Rule 1: Bare except clause
  - Rule 2: print() for error reporting
  - Rule 4: Hardcoded API key (fake, for testing)
"""


def fetch_external_data(url: str) -> dict:
    """Simulated data fetch - contains intentional violations."""
    # VIOLATION: Hardcoded API key (Rule 4) - Use os.environ.get() instead
    API_KEY = "gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    
    try:
        # Simulate a request that might fail
        response = _mock_request(url, API_KEY)
        return response
    except:
        # VIOLATION: Bare except (Rule 1) - Should use except Exception as e:
        print(f"Failed to fetch data from {url}")
        # VIOLATION: print() for errors (Rule 2) - Use logging instead
        return {}


def _mock_request(url: str, key: str) -> dict:
    """Placeholder - would make actual HTTP request."""
    return {"status": "ok"}


def parse_json_safely(raw: str) -> dict | None:
    """Another bare except for Tanagram to catch."""
    try:
        import json
        return json.loads(raw)
    except:
        # VIOLATION: Bare except - swallows JSONDecodeError, ValueError, etc.
        return None
