"""
Консольная версия поиска ближайшего объекта
с использованием k-d дерева
"""

import argparse
from tree import KDTree
from osm import load_objects
from geo import project, haversine


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", required=True)
    parser.add_argument("--lat", type=float, required=True)
    parser.add_argument("--lon", type=float, required=True)
    parser.add_argument("--radius", type=int, default=1000)
    args = parser.parse_args()

    objects = load_objects(args.kind, args.lat, args.lon, args.radius)
    if not objects:
        print("Объекты не найдены.")
        return

    tree = KDTree()
    for obj in objects:
        x, y = project(obj["lat"], obj["lon"], args.lat, args.lon)
        tree.insert((x, y), obj)

    node = tree.nearest((0, 0))
    obj = node.data
    dist = haversine(args.lat, args.lon, obj["lat"], obj["lon"])

    print("Название:", obj["name"])
    print("Адрес   :", obj["address"])
    print(f"Расстояние: {dist:.1f} м")


if __name__ == "__main__":
    main()
