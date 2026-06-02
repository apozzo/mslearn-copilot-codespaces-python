#!/usr/bin/env python3
"""
Health check script that pings the /health endpoint and prints the result.
"""

import requests
import sys


def check_health(base_url: str = "http://localhost:8000") -> bool:
    """
    Ping the /health endpoint and print the result.

    Args:
        base_url: The base URL of the application (default: http://localhost:8000)

    Returns:
        True if health check passes, False otherwise
    """
    health_url = f"{base_url}/health"

    try:
        response = requests.get(health_url, timeout=5)
        response.raise_for_status()

        print(f"✓ Health check passed")
        print(f"  Status Code: {response.status_code}")
        print(f"  Response: {response.text}")
        return True

    except requests.exceptions.ConnectionError as e:
        print(f"✗ Failed to connect to {health_url}")
        print(f"  Error: {e}")
        return False
    except requests.exceptions.Timeout:
        print(f"✗ Request to {health_url} timed out")
        return False
    except requests.exceptions.HTTPError as e:
        print(f"✗ Health check failed with status code {response.status_code}")
        print(f"  Error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error during health check: {e}")
        return False


if __name__ == "__main__":
    success = check_health()
    sys.exit(0 if success else 1)
