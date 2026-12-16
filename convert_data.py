import csv
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def convert(row):
    """Keep the study attributes and convert WGS 84 coordinates to GeoJSON."""
    longitude = float(row.pop("longitude"))
    latitude = float(row.pop("latitude"))
    geometry_type = row.pop("geometry_type")
    raw_coordinates = row.pop("geometry_coordinates")

    if geometry_type == "Point":
        coordinates = [longitude, latitude]
    elif geometry_type == "Polygon":
        coordinates = json.loads(raw_coordinates)
        for ring in coordinates:
            if len(ring) < 4 or ring[0] != ring[-1]:
                raise ValueError(f"{row['id']}: invalid polygon ring")
    else:
        raise ValueError(f"{row['id']}: unsupported geometry {geometry_type}")

    return {
        "type": "Feature",
        "id": row["id"],
        "geometry": {"type": geometry_type, "coordinates": coordinates},
        "properties": {**row, "latitude": latitude, "longitude": longitude},
    }


if __name__ == "__main__":
    with (DATA / "hazard.csv").open(encoding="utf-8-sig", newline="") as source:
        features = [convert(row) for row in csv.DictReader(source)]
    if len({feature["id"] for feature in features}) != len(features):
        raise ValueError("Feature IDs must be unique")
    collection = {"type": "FeatureCollection", "features": features}
    (DATA / "hazard.geojson").write_text(
        json.dumps(collection, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Converted {len(features)} features.")
