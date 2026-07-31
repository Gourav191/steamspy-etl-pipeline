from dataclasses import dataclass,field
@dataclass
class TransformedGame:
    game_data:dict=field(default_factory=dict)
    snapshot_data:dict=field(default_factory=dict)
    genres:list=field(default_factory=list)
    developers:list=field(default_factory=list)
    publishers:list=field(default_factory=list)
    tags:list=field(default_factory=list)
    languages:list=field(default_factory=list)