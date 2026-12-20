"""يحوّل شيب فايل جنوب سيناء (Web Mercator) إلى GeoJSON (WGS84) خفيف للويب.
الاستخدام:  python tools/prepare_data.py southsinai0.shp
pip install pyshp shapely pyproj
"""
import sys, json, shapefile
from shapely.geometry import shape, mapping
from shapely.ops import transform
from pyproj import Transformer

src = sys.argv[1] if len(sys.argv) > 1 else "southsinai0.shp"
tr = Transformer.from_crs(3857, 4326, always_xy=True).transform
r = shapefile.Reader(src, encoding="utf-8")

def num(v, default=0.0):
    try: return float(str(v).replace(",", "."))
    except: return default

def fix(s):  # توحيد بعض الإملاءات
    s = (s or "").strip()
    return s.replace("املاك", "أملاك").replace("اوقاف", "أوقاف")

polys, pts = [], []
for sr in r.shapeRecords():
    d = sr.record.as_dict()
    g = transform(tr, shape(sr.shape.__geo_interface__))
    g = g.buffer(0).simplify(0.00001, preserve_topology=True)
    p = g.representative_point()
    props = {
        "id": int(d["id_south_s"] or 0), "name": (d["name"] or "").strip(),
        "cat": (d["tasnef"] or "").strip(), "grp": (d["tasnef_2"] or "").strip(),
        "sec": (d["sec_name_a"] or "").replace("قسم", "").strip(),
        "area_name": (d["ssec_name_"] or "").strip(), "city": (d["city"] or "").strip(),
        "usage": (d["usage"] or "").strip(), "prop": fix(d["property"]),
        "status": (d["building_1"] or "").strip(), "structure": (d["building_s"] or "").strip(),
        "n_buildings": int(num(d["number_of_"])), "floors": int(num(d["number_of1"])),
        "height": round(num(d["building_e"]), 1), "area_m2": round(num(d["area_m2"]), 1),
        "elec": d["connected_"], "gas": d["connected1"], "water": d["connecte_1"], "sewer": d["connecte_2"],
        "address": (d["address"] or "").strip(), "desc": (d["descriptio"] or "").strip(),
        "updated": (d["last_data_"] or "").strip(), "source": (d["data_sourc"] or "").strip(),
    }
    polys.append({"type": "Feature", "properties": props, "geometry": mapping(g)})
    pts.append({"type": "Feature", "properties": props,
                "geometry": {"type": "Point", "coordinates": [round(p.x, 6), round(p.y, 6)]}})

def dump(name, feats):
    with open(f"data/{name}.geojson", "w", encoding="utf-8") as f:
        json.dump({"type": "FeatureCollection", "features": feats}, f, ensure_ascii=False,
                  separators=(",", ":"), default=lambda o: round(o, 6))
dump("facilities_polygons", polys); dump("facilities_points", pts)
print(len(polys), "features")
