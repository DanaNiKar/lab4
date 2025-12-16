"""
Геометрические функции:
- haversine: расстояние между точками (для вывода пользователю)
- project  : проекция координат в плоскость (для евклидова поиска)
"""

import math

R = 6371000  # радиус Земли


def haversine(lat1, lon1, lat2, lon2):
    """Географическое расстояние между точками (м)"""
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def project(lat, lon, lat0, lon0):
    """
    Проекция широты/долготы в локальную декартову систему координат.
    Используется для евклидового расстояния в k-d дереве
    """
    x = math.radians(lon - lon0) * R
    y = math.radians(lat - lat0) * R
    return x, y
