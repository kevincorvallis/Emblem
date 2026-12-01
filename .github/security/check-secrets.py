#!/usr/bin/env python3
"""Reject privileged cloud keys in tracked files without printing their values."""
import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

PATTERNS = (
    ("OpenAI project key", re.compile(r"(?<![A-Za-z0-9_-])sk-proj-[A-Za-z0-9_-]{60,}")),
    ("Supabase secret key", re.compile(r"(?<![A-Za-z0-9_-])sb_secret_[A-Za-z0-9_-]{20,}")),
)
JWT = re.compile(r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+")


def findings(text):
    for label, pattern in PATTERNS:
        for match in pattern.finditer(text):
            yield label, text.count("\n", 0, match.start()) + 1, hashlib.sha256(match.group().encode()).hexdigest()
    for match in JWT.finditer(text):
        parts = match.group().split(".")
        try:
            payload = json.loads(base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4)))
        except (ValueError, UnicodeDecodeError):
            continue
        # Cloud service-role keys carry a project ref. Local development keys and
        # short test fixtures do not establish a production credential leak.
        if (payload.get("role") == "service_role" and payload.get("ref")
                and payload.get("iss") == "supabase" and len(parts[2]) == 43):
            yield "Supabase cloud service-role key", text.count("\n", 0, match.start()) + 1, hashlib.sha256(match.group().encode()).hexdigest()


def main():
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    paths = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"]).split(b"\0")
    fixture_file = root / ".github/security/secret-fixtures.json"
    fixtures = json.loads(fixture_file.read_text()) if fixture_file.is_file() else []
    allowed = {(item["path"], item["sha256"]) for item in fixtures
               if "/tests/" in "/" + item["path"] or "/__tests__/" in "/" + item["path"]}
    count = 0
    for raw in paths:
        if not raw:
            continue
        relative = raw.decode("utf-8", "surrogateescape")
        path = root / relative
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 5 * 1024 * 1024:
            continue
        data = path.read_bytes()
        if b"\0" in data:
            continue
        for label, line, digest in findings(data.decode("utf-8", "replace")):
            if (relative, digest) in allowed:
                continue
            print(f"{relative}:{line}: {label}; remove and rotate the credential")
            count += 1
    if count:
        print(f"Rejected {count} privileged credential occurrence(s). Values were not printed.")
        return 1
    print("No targeted privileged cloud-key patterns found in tracked text files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
