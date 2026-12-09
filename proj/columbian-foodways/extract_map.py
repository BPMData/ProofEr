"""Extract Natural Earth 1:10m country polygons into a compact, projected SVG path JSON."""
import json
import math
import struct
from pathlib import Path

SRC_DIR = Path("/Users/murphb/Documents/Github/ChefBot/assets/maps/source/ne_10m_admin_0_countries")
SHP_PATH = SRC_DIR / "ne_10m_admin_0_countries.shp"
DBF_PATH = SRC_DIR / "ne_10m_admin_0_countries.dbf"
OUT_PATH = Path(__file__).resolve().parent / "world_map_data.json"

HIGHLIGHT_A3 = {
    "IRL", "ITA", "IND", "THA",
    "GHA", "NGA", "SEN", "BEN", "CIV", "MLI", "AGO", "COD",
    "PER", "MEX", "BRA", "ESP", "PRT", "CHN", "HUN", "PHL",
}


def project_nat_earth(lon_deg: float, lat_deg: float) -> tuple[float, float]:
    """Natural Earth projection (Savric et al., 2011) mapped onto 1200x600 SVG viewBox."""
    lon = math.radians(max(-179.9, min(179.9, lon_deg)))
    phi = math.radians(max(-89.9, min(89.9, lat_deg)))
    phi2 = phi * phi
    phi4 = phi2 * phi2
    l_factor = (
        0.8707
        - 0.131979 * phi2
        - 0.013791 * phi4
        + 0.003971 * phi4 * phi2
        - 0.001529 * phi4 * phi4
    )
    y_val = (
        1.007226 * phi
        + 0.015085 * phi * phi2
        - 0.044475 * phi * phi4
        + 0.028874 * phi * phi4 * phi2
        - 0.005916 * phi * phi4 * phi4
    )
    nx = lon * l_factor  # approx [-2.735, 2.735]
    ny = y_val           # approx [-1.45, 1.45]
    # Frame lat [-56, 76], lon [-168, 168] comfortably into 1200x600
    x = 600.0 + (nx / 2.74) * 585.0
    y = 338.0 - (ny / 1.38) * 315.0
    return (round(x, 1), round(y, 1))


def read_dbf_records(path: Path) -> list[dict]:
    with path.open("rb") as f:
        num_rec, hdr_len, rec_len = struct.unpack("<4xIHH20x", f.read(32))
        fields = []
        while f.tell() < hdr_len - 1:
            fd = f.read(32)
            if not fd or fd[0] == 0x0D:
                break
            name = fd[:11].split(b"\x00", 1)[0].decode("ascii", "ignore")
            flen = fd[16]
            fields.append((name, flen))
        f.seek(hdr_len)
        records = []
        for _ in range(num_rec):
            raw = f.read(rec_len)
            if not raw or raw[0] == 0x2A:
                records.append({})
                continue
            pos = 1
            row = {}
            for name, flen in fields:
                val = raw[pos : pos + flen].decode("utf-8", "replace").strip()
                if name in ("ADMIN", "ADM0_A3", "NAME", "CONTINENT"):
                    row[name] = val
                pos += flen
            records.append(row)
        return records


def dp_simplify(pts: list[tuple[float, float]], tol: float) -> list[tuple[float, float]]:
    if len(pts) <= 4:
        return pts
    # Iterative Douglas-Peucker
    keep = [False] * len(pts)
    keep[0] = True
    keep[-1] = True
    stack = [(0, len(pts) - 1)]
    tol2 = tol * tol
    while stack:
        i0, i1 = stack.pop()
        if i1 <= i0 + 1:
            continue
        ax, ay = pts[i0]
        bx, by = pts[i1]
        dx, dy = bx - ax, by - ay
        len2 = dx * dx + dy * dy
        best_d2 = -1.0
        best_i = -1
        for k in range(i0 + 1, i1):
            px, py = pts[k]
            if len2 == 0.0:
                d2 = (px - ax) ** 2 + (py - ay) ** 2
            else:
                t = ((px - ax) * dx + (py - ay) * dy) / len2
                t = 0.0 if t < 0.0 else (1.0 if t > 1.0 else t)
                qx, qy = ax + t * dx, ay + t * dy
                d2 = (px - qx) ** 2 + (py - qy) ** 2
            if d2 > best_d2:
                best_d2 = d2
                best_i = k
        if best_d2 > tol2 and best_i != -1:
            keep[best_i] = True
            stack.append((i0, best_i))
            stack.append((best_i, i1))
    return [pts[i] for i, k in enumerate(keep) if k]


def ring_area_deg(ring: list[tuple[float, float]]) -> float:
    area = 0.0
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        area += x1 * y2 - x2 * y1
    return abs(area) * 0.5


def crosses_antimeridian(ring: list[tuple[float, float]]) -> bool:
    for i in range(len(ring) - 1):
        if abs(ring[i + 1][0] - ring[i][0]) > 180.0:
            return True
    return False


def main() -> None:
    records = read_dbf_records(DBF_PATH)
    countries = []
    graticule = []

    # Build graticule lines for copperplate look
    for lon in range(-150, 180, 30):
        pts = [project_nat_earth(lon, lat) for lat in range(-56, 78, 4)]
        graticule.append("M" + "L".join(f"{x},{y}" for x, y in pts))
    for lat in (-40, -23.4, 0, 23.4, 45, 66.5):
        pts = [project_nat_earth(lon, lat) for lon in range(-175, 178, 5)]
        graticule.append("M" + "L".join(f"{x},{y}" for x, y in pts))

    with SHP_PATH.open("rb") as f:
        f.seek(100)
        idx = 0
        while True:
            hdr = f.read(8)
            if len(hdr) < 8:
                break
            _, content_len_words = struct.unpack(">II", hdr)
            body = f.read(content_len_words * 2)
            rec = records[idx] if idx < len(records) else {}
            idx += 1

            a3 = rec.get("ADM0_A3", "")
            name = rec.get("NAME", rec.get("ADMIN", ""))
            if a3 == "ATA" or name == "Antarctica":
                continue

            stype = struct.unpack("<I", body[:4])[0]
            if stype not in (5, 15, 25):
                continue

            num_parts, num_points = struct.unpack("<II", body[36:44])
            parts = struct.unpack(f"<{num_parts}I", body[44 : 44 + 4 * num_parts])
            pts_offset = 44 + 4 * num_parts
            raw_pts = [
                struct.unpack("<dd", body[pts_offset + 16 * i : pts_offset + 16 * (i + 1)])
                for i in range(num_points)
            ]

            is_hi = a3 in HIGHLIGHT_A3
            min_area_deg = 0.08 if is_hi else 0.35
            px_tol = 0.9 if is_hi else 1.8

            path_cmds = []
            for p_i, start in enumerate(parts):
                end = parts[p_i + 1] if p_i + 1 < num_parts else num_points
                ring = raw_pts[start:end]
                if len(ring) < 4 or crosses_antimeridian(ring):
                    continue
                if ring_area_deg(ring) < min_area_deg:
                    continue
                # Clamp extreme northern Arctic beyond 78N
                proj = [project_nat_earth(lon, min(77.0, max(-57.0, lat))) for lon, lat in ring]
                simp = dp_simplify(proj, px_tol)
                if len(simp) < 3:
                    continue
                # Deduplicate consecutive identical rounded coords
                dedup = [simp[0]]
                for pt in simp[1:]:
                    if pt != dedup[-1]:
                        dedup.append(pt)
                if len(dedup) < 3:
                    continue
                cmd = "M" + "L".join(f"{x},{y}" for x, y in dedup) + "Z"
                path_cmds.append(cmd)

            if path_cmds:
                countries.append({
                    "a3": a3,
                    "name": name,
                    "hi": is_hi,
                    "d": "".join(path_cmds),
                })

    out = {"viewBox": "0 0 1200 600", "graticule": graticule, "countries": countries}
    OUT_PATH.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {OUT_PATH.name}: {len(countries)} countries, {OUT_PATH.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
