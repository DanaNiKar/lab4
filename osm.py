"""
Загрузка объектов через Overpass API (OpenStreetMap)
"""

import requests

OVERPASS_URL = "https://overpass-api.de/api/interpreter"


def load_objects(kind: str, lat: float, lon: float, radius: int):
    radius = int(radius)

    query = f"""
    [out:json][timeout:15];
    (
      node["amenity"="{kind}"](around:{radius},{lat},{lon});
      way["amenity"="{kind}"](around:{radius},{lat},{lon});
      relation["amenity"="{kind}"](around:{radius},{lat},{lon});
    );
    out center tags;
    """

    try:
        r = requests.post(OVERPASS_URL, data=query.encode("utf-8"), timeout=20)
        if r.status_code != 200:
            return []
        data = r.json()
    except requests.exceptions.RequestException:
        return []

    result = []
    for el in data.get("elements", []):
        tags = el.get("tags", {}) or {}

        lat_el = el.get("lat")
        lon_el = el.get("lon")

        if lat_el is None or lon_el is None:
            center = el.get("center") or {}
            lat_el = center.get("lat")
            lon_el = center.get("lon")

        if lat_el is None or lon_el is None:
            continue

        address = ", ".join(filter(None, [
            tags.get("addr:street"),
            tags.get("addr:housenumber"),
            tags.get("addr:city")
        ]))

        result.append({
            "lat": float(lat_el),
            "lon": float(lon_el),
            "name": tags.get("name", "Без названия"),
            "address": address
        })

    return result
