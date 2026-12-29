from dataclasses import dataclass, field

# Represents a parsed MITRE ATT&CK technique with its identifier, name, description, and reference URL.
@dataclass
class Technique:
    id: str
    name: str
    description: str
    url: str

    # Added additional ATT&CK metadata
    tactics: list[str] = field(default_factory=list)
    platforms: list[str] = field(default_factory=list)
    data_sources: list[str] = field(default_factory=list)

    # How real groups and software have used the technique (ATT&CK "procedure examples")
    procedures: list[str] = field(default_factory=list)

