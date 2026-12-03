// hud_themes.js - Theme selector metadata and active theme resolution for KBAlPLTE
// Replaces 'eco' with 'alpina2.0'.

export const HUD_THEMES = [
  { key: "alpina2.0", label: "Alpina 2.0", layout: "alpina2.0.json" },
  { key: "apex", label: "Apex", layout: "apex.json" },
  { key: "hybrid", label: "Hybrid", layout: "hybrid.json" },
  { key: "m_perf", label: "M Performance", layout: "m_perf.json" },
  { key: "minimal", label: "Minimal", layout: "minimal.json" },
  { key: "retro", label: "Retro", layout: "retro.json" },
  { key: "sport_plus", label: "Sport Plus", layout: "sport_plus.json" },
  { key: "track", label: "Track", layout: "track.json" },
];

export function resolveThemeKey(selectedKey) {
  if (!selectedKey) return "alpina2.0";
  if (selectedKey === "eco") return "alpina2.0";
  return selectedKey;
}
