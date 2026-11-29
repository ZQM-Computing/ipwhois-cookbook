#!/usr/bin/env python3
"""Normalize an IP WHOIS lookup into a compact record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"query":"198.51.100.30","asn":"AS64500","country":"US"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"ip": data.get("query", ""), "asn": data.get("asn", ""), "country": data.get("country", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
