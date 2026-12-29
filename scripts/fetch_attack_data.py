"""Download the pinned Enterprise ATT&CK bundle into data/raw/ and verify it."""
import hashlib
import sys
import urllib.request
from pathlib import Path

VERSION = "20.2"
URL = (
    "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/"
    f"enterprise-attack/enterprise-attack-{VERSION}.json"
)
SHA256 = "3c1241303e9bac247574e1754c37cb0c21358b322fa95e6475c454c279b0a577"
DESTINATION = Path(__file__).resolve().parents[1] / "data" / "raw" / f"enterprise-attack-{VERSION}.json"


def main() -> None:
    with urllib.request.urlopen(URL) as response:
        content = response.read()

    if hashlib.sha256(content).hexdigest() != SHA256:
        sys.exit("Checksum mismatch: file not saved.")

    DESTINATION.write_bytes(content)
    print(f"Saved {DESTINATION}")


if __name__ == "__main__":
    main()
