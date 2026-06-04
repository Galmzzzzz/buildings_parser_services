from .building import Building
from typing import Optional


class BuildingsDict:
    def __init__(self):
         self._by_name: dict[str, Building] = {}

    def find_by_name(self, name: str) -> Building | None:
        
        return self._by_name.get(name.lower())

    def add(self, building: Building) -> None:
        key = building.name.lower()
        self._by_name[key] = building