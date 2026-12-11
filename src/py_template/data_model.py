from dataclasses import dataclass, field

@dataclass
class Entry:
    name: str
    description: str
    is_thing: bool = False
    thing_list: list[str] = field(default_factory=list)