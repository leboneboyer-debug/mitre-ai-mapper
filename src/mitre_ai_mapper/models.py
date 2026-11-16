from dataclasses import dataclass


@dataclass
class Technique:
    id: str
    name: str
    description: str
    url: str
