import json
import logging
from typing import List

from models.building import Building
from models.location import Location
from models.geo import GeoObject
from models.developer import Developer
from models.image import Image
from models.buildingDict import BuildingsDict

logger = logging.getLogger(__name__)

def parse_building(raw: dict) -> Building:
    try:

        # SAFE location parsing
        location_raw = raw.get("location")

        location = None
        if location_raw and location_raw.get("lat") is not None and location_raw.get("lng") is not None:
            location = Location(
                lat=location_raw["lat"],
                lng=location_raw["lng"]
            )

        city = GeoObject(
            id=raw["mainGeoObject"]["id"],
            name=raw["mainGeoObject"]["name"]
        )

        developers = [
            Developer(
                developer_id=d.get("developerId"),
                name=d.get("name"),
                link=d.get("link"),
                is_branded=d.get("isBranded"),
                hex_color=d.get("hexColor"),
                logo=d.get("logoWhiteNoTextSvg")
            )
            for d in raw.get("developers", [])
        ]

        images = []
        for img in raw.get("images", []):
            media = img.get("mediaSrc", {}).get("default", {})
            if media.get("x1") and media.get("x2"):
                images.append(
                    Image(
                        x1=media["x1"],
                        x2=media["x2"]
                    )
                )

        return Building(
            building_id=raw["buildingId"],
            name=raw["name"],
            address=raw["address"],
            url=raw["url"],
            city=city,
            district=raw.get("subLocalityNominative"),
            min_price=raw.get("minPrice"),
            min_price_sqm=raw.get("minPriceSqm"),
            status=raw["status"],
            sales_status=raw["salesStatus"],
            location=location,  # SAFE
            developers=developers,
            images=images
        )

    except KeyError as e:
        logger.error(
            "Отсутствует обязательное поле в building",
            extra={"missing_field": str(e)}
        )
        raise

    except Exception:
        logger.exception("Ошибка при парсинге building")
        raise



def load_buildings_from_file(path: str) ->  BuildingsDict:
    with open(path, "r", encoding="utf-8") as file:
        payload = json.load(file)

    buildings_raw = payload["data"]["buildings"]
    index = BuildingsDict()


    # buildings: List[Building] = []
    for raw_building in buildings_raw:
        building = parse_building(raw_building)
        # buildings.append(building)
        index.add(building)


    return index

