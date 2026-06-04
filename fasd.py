class Building:
    def __init__(self, name: str, year: int):
        self.name = name
        self.year = year
    
    def __repr__(self):
        return f"Building(name='{self.name}', year={self.year})"


class Buildings:
    def __init__(self, buildings: list[Building] | None = None):
        self._buildings = {}
        
        if buildings:
            for building in buildings:
                self.add(building)
    
    def add(self, building: Building):
        self._buildings[building.name] = building
    
    def remove(self, name: str):
        self._buildings.pop(name, None)
    
    def find_by_name(self, name: str) -> Building | None:
        return self._buildings.get(name)
    
    def __len__(self):
        return len(self._buildings)
    
    def __iter__(self):
        return iter(self._buildings.values())
    
    def __getitem__(self, key):
        if isinstance(key, int):
            return list(self._buildings.values())[key]
        return self._buildings[key]

    def __contains__(self, name: str):
        return name in self._buildings
    
    def get_all(self) -> list[Building]:
        return list(self._buildings.values())
    
    def __repr__(self):
        return f"Buildings({list(self._buildings.values())})"
