"""gen_alpina2_0.py - generates the Alpina 2.0 HUD layout from the Eco mode structure
(replaces eco.json with alpina2.0.json), then calls badge_spot.apply(path).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
LAYOUTS_DIR = os.path.join(ROOT, 'apps', 'kurdbimmer_themes', 'hud', 'layouts')
OUT_PATH = os.path.join(LAYOUTS_DIR, 'alpina2.0.json')

if HERE not in sys.path:
    sys.path.insert(0, HERE)

try:
    import badge_spot
except ImportError:
    badge_spot = None


def build_layout():
    return {
        "schemaVersion": 1,
        "name": "Alpina 2.0",
        "theme": "alpina2.0",
        "_about": (
            "Alpina 2.0 cluster layout generated from the Eco mode structure by tools/gen_alpina2_0.py "
            "(replaces eco.json with alpina2.0.json)."
        ),
        "widgets": [
            {
                "id": "speed_ring",
                "type": "radial",
                "signal": "speed_kph",
                "min": 0,
                "max": 260,
                "efficient_range": [80, 115],
                "x": 240,
                "y": 90,
                "w": 420,
                "h": 420,
            },
            {
                "id": "temp_inner_ring",
                "type": "radial",
                "signal": "coolant_temp_c",
                "min": 50,
                "max": 130,
                "thickness": "thin",
                "x": 275,
                "y": 125,
                "w": 350,
                "h": 350,
            },
            {
                "id": "power_ring",
                "type": "radial",
                "signal": "power_pct",
                "min": 0,
                "max": 100,
                "x": 1260,
                "y": 90,
                "w": 420,
                "h": 420,
            },
            {
                "id": "fuel_inner_ring",
                "type": "radial",
                "signal": "fuel_pct",
                "min": 0,
                "max": 100,
                "thickness": "thin",
                "x": 1295,
                "y": 125,
                "w": 350,
                "h": 350,
            },
            {
                "id": "top_outside_temp",
                "type": "text",
                "id_role": "outside_temp_top",
                "content": "{u:temp}",
                "x": 760,
                "y": 24,
                "w": 160,
                "h": 44,
                "align": "right",
            },
            {
                "id": "top_clock",
                "type": "text",
                "id_role": "clock_top",
                "content": "{clock}",
                "x": 1000,
                "y": 24,
                "w": 160,
                "h": 44,
                "align": "left",
            },
            {
                "id": "drive_mode",
                "type": "text",
                "content": "{drive_mode}",
                "x": 820,
                "y": 220,
                "w": 280,
                "h": 44,
                "align": "center",
                "toggle": "!mapUp",
            },
            {
                "id": "gear_indicator",
                "type": "text",
                "content": "{gear}",
                "x": 860,
                "y": 270,
                "w": 200,
                "h": 54,
                "align": "center",
                "toggle": "!mapUp",
            },
            {
                "id": "perspective_floor",
                "type": "floor",
                "style": "glow_perspective",
                "x": 360,
                "y": 470,
                "w": 1200,
                "h": 140,
                "toggle": "!mapUp",
            },
            {
                "id": "bottom_range",
                "type": "text",
                "content": "{range}",
                "x": 640,
                "y": 620,
                "w": 200,
                "h": 44,
                "align": "center",
            },
            {
                "id": "bottom_clock",
                "type": "text",
                "content": "{clock}",
                "x": 860,
                "y": 620,
                "w": 200,
                "h": 44,
                "align": "center",
            },
            {
                "id": "bottom_outside_temp",
                "type": "text",
                "content": "{u:temp}",
                "x": 1080,
                "y": 620,
                "w": 200,
                "h": 44,
                "align": "center",
            },
            {
                "id": "gauge_mask",
                "type": "mask",
                "color": "#000000",
                "target": "oem_gauges",
                "x": 0,
                "y": 0,
                "w": 1920,
                "h": 720,
            },
        ],
    }


def main():
    os.makedirs(LAYOUTS_DIR, exist_ok=True)
    data = build_layout()
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    print("Wrote:", OUT_PATH)
    if badge_spot is not None:
        applied = badge_spot.apply(OUT_PATH)
        print("badge_spot.apply:", applied)


if __name__ == "__main__":
    main()
