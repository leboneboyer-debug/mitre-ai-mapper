from dataclasses import dataclass

# Represents a parsed MITRE ATT&CK technique with its identifier, name, description, and reference URL.
@dataclass
class Technique:
    id: str
    name: str
    description: str
    url: str
