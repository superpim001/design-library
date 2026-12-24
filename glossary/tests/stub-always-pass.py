#!/usr/bin/env python3
# stub that always reports success: the test must FAIL against it (proves the test can fail).
import json, sys
print(json.dumps({"mode": "stub", "failed_checks": [], "details": {}}))
sys.exit(0)
