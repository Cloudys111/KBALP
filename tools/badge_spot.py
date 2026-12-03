"""badge_spot.py - puts the badge on every theme: one "badgemark" widget per layout (shared/hud.js: the owner's logo PNG for the model
the Badge tab picked, else its name as text), at a spot of the theme that is free. The generators call apply(path) after writing their
layout; `python3 tools/badge_spot.py` does it for every layout (hybrid.json has no generator). It replaces a badge text widget a layout
had (apex, hybrid) and an earlier badgemark, so it can run again and again.

SPOTS: layout -> (x, y, w, h, align, font, colour role, toggle). A toggle of "!mapUp" hides it while the Waze map window covers the spot.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LAYOUTS = os.path.join(HERE, '..', 'apps', 'kurdbimmer_themes', 'hud', 'layouts')
SPOTS = {
    'alpina2.0':   (800, 330, 320, 80, 'center', 'badge', 'dim', '!mapUp'),
    'apex':        (810, 22, 300, 64, 'center', 'badge', 'dim', None),
    'hybrid':      (810, 420, 300, 60, 'center', 'badge', 'dim', '!mapUp'),
    'm_perf':      (780, 435, 360, 56, 'center', 'badge', 'dim', '!mapUp'),
    'minimal':     (810, 445, 300, 50, 'center', 'badge', 'dim', '!mapUp'),
    'retro':       (810, 430, 300, 56, 'center', 'badge', 'dim', '!mapUp'),
    'sport_plus':  (780, 435, 360, 56, 'center', 'badge', 'dim', '!mapUp'),
    'track':       (810, 440, 300, 52, 'center', 'badge', 'dim', '!mapUp'),
}


def _make_widget(spec):
    x, y, w, h, align, font, colour, toggle = spec
    widget = {
        'id': 'badgemark',
        'type': 'badgemark',
        'x': x,
        'y': y,
        'w': w,
        'h': h,
        'align': align,
        'font': font,
        'colour': colour,
    }
    if toggle:
        widget['toggle'] = toggle
    return widget


def apply(path):
    base = os.path.splitext(os.path.basename(path))[0]
    spec = SPOTS.get(base)
    if not spec or not os.path.isfile(path):
        return False
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    widgets = data.get('widgets')
    if not isinstance(widgets, list):
        return False
    filtered = [
        w for w in widgets
        if not (
            w.get('id') == 'badgemark'
            or w.get('type') == 'badgemark'
            or (w.get('type') == 'text' and w.get('id') in ('badge', 'badge_text', 'model_badge'))
        )
    ]
    filtered.append(_make_widget(spec))
    data['widgets'] = filtered
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
        f.write('\n')
    return True


def main():
    targets = sys.argv[1:]
    if targets:
        for target in targets:
            ok = apply(target)
            print(target, ok)
        return
    if not os.path.isdir(LAYOUTS):
        print(f"Layouts directory not found: {LAYOUTS}")
        return
    for name in sorted(os.listdir(LAYOUTS)):
        if name.endswith('.json'):
            path = os.path.join(LAYOUTS, name)
            print(name, apply(path))


if __name__ == '__main__':
    main()
