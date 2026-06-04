from .building import Building
from typing import Optional
from itertools import islice

class BuildingsDict:
    def __init__(self):
         self._by_name: dict[str, Building] = {}

    def find_by_name(self, name: str) -> Building | None:
        
        return self._by_name.get(name.lower())

    def get_buildings(self, start: int = 0, count: Optional[int] = None) -> list[Building]:
        buildings = list(self._by_name.values())
    
        if count is None:
            return [buildings[start]] if start < len(buildings) else []  # всегда список
    
        return buildings[start:start+count]

    
    def get_buildings_name(self, num: int):
        if num < 0:
            return None
        return [b.name for b in islice(self._by_name.values(), num)]

    def add(self, building: Building) -> None:
        key = building.name.lower()
        self._by_name[key] = building

    def __str__(self) -> str:
        return f"BuildingsDict(size={len(self._by_name)})"


    def count(self) -> int:
        return len(self._by_name)