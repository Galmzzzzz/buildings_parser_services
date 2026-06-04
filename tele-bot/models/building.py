from dataclasses import dataclass
from typing import List, Optional

from .location import Location
from .geo import GeoObject
from .developer import Developer
from .image import Image


@dataclass
class Building:
    building_id: int
    name: str
    address: str
    url: str
    city: GeoObject
    district: Optional[str]
    min_price: Optional[int]
    min_price_sqm: Optional[int]
    status: str
    sales_status: str
    location: Optional[Location]
    developers: List[Developer]
    images: List[Image]


    def pretty_print(self) -> None:
        print("=" * 50)
        print(f"🏢 {self.name}")
        print(f"📍 Адрес: {self.address}")
        print(f"🌍 Город: {self.city.name}")
        if self.district:
            print(f"🏘 Район: {self.district}")

        print(f"📌 Статус: {self.status} / {self.sales_status}")

        if self.min_price:
            print(f"💰 Цена от: {self.min_price:,} ₸")
        if self.min_price_sqm:
            print(f"📐 Цена за м²: {self.min_price_sqm:,} ₸")

        print(f"📍 Координаты: {self.location.lat}, {self.location.lng}")

        if self.developers:
            print("👷 Застройщики:")
            for d in self.developers:
                print(f"   • {d.name}")

        print(f"🖼 Изображений: {len(self.images)}")
        print(f"🔗 URL: {self.url}")


    def __eq__(self, other):
        if isinstance(other, Building):
            return (self.min_price or 0) == (other.min_price or 0)
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Building):
            return (self.min_price or float('inf')) < (other.min_price or float('inf'))
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Building):
            return (self.min_price or 0) > (other.min_price or 0)
        return NotImplemented
    

    def __len__(self):
        return len(self.name)
    


    def format_message(self) -> str:
        developers = ", ".join(d.name for d in self.developers) if self.developers else "—"

        min_price = f"{self.min_price:,} ₸" if self.min_price else "—"
        min_price_sqm = f"{self.min_price_sqm:,} ₸" if self.min_price_sqm else "—"
        district = self.district if self.district else "—"

        return (
            f"🏢 <b>{self.name}</b>\n\n"
            f"📍 <b>Адрес:</b> {self.address}\n"
            f"🌍 <b>Город:</b> {self.city.name}\n"
            f"🏘 <b>Район:</b> {district}\n\n"
            f"📌 <b>Статус:</b> {self.status} / {self.sales_status}\n\n"
            f"💰 <b>Цена от:</b> {min_price}\n"
            f"📐 <b>Цена за м²:</b> {min_price_sqm}\n\n"
            f"📍 <b>Координаты:</b> {self.location.lat}, {self.location.lng}\n\n"
            f"👷 <b>Застройщик:</b> {developers}\n\n"
            f"🔗 <a href='{self.url}'>Подробнее</a>"
        )

    