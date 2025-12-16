"""
Графическое приложение:
- выбор типа объекта
- выбор точки кликом по карте
- выбор района поиска
- поиск ближайшего объекта с помощью k-d дерева
"""

from flask import Flask, render_template, request, jsonify
from tree import KDTree
from osm import load_objects
from geo import project, haversine

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("map.html")


@app.route("/nearest", methods=["POST"])
def nearest():
    data = request.json
    lat = float(data["lat"])
    lon = float(data["lon"])
    kind = str(data["kind"])
    radius = int(data["radius"])

    objects = load_objects(kind, lat, lon, radius)
    if not objects:
        return jsonify({"error": "Объекты не найдены или сервис OSM недоступен"}), 200

    tree = KDTree()
    for obj in objects:
        x, y = project(obj["lat"], obj["lon"], lat, lon)
        tree.insert((x, y), obj)

    node = tree.nearest((0, 0))
    if node is None:
        return jsonify({"error": "Не удалось найти ближайший объект"}), 200

    obj = node.data
    distance = haversine(lat, lon, obj["lat"], obj["lon"])

    return jsonify({
        "nearest": obj,
        "distance": round(distance, 1)
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
