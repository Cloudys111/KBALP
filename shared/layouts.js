// layouts.js - HUD layout definitions and registry for KBAlPLTE
// Replaces legacy 'eco' theme/layout entries with 'alpina2.0'.

export const LAYOUTS = {
  "alpina2.0": {
    id: "alpina2.0",
    name: "Alpina 2.0",
    layoutFile: "alpina2.0.json",
    baseTheme: "alpina2.0",
    supportsWazeWindow: true,
  },
  apex: {
    id: "apex",
    name: "Apex",
    layoutFile: "apex.json",
    baseTheme: "apex",
    supportsWazeWindow: false,
  },
  hybrid: {
    id: "hybrid",
    name: "Hybrid",
    layoutFile: "hybrid.json",
    baseTheme: "hybrid",
    supportsWazeWindow: true,
  },
  m_perf: {
    id: "m_perf",
    name: "M Performance",
    layoutFile: "m_perf.json",
    baseTheme: "m_perf",
    supportsWazeWindow: true,
  },
  minimal: {
    id: "minimal",
    name: "Minimal",
    layoutFile: "minimal.json",
    baseTheme: "minimal",
    supportsWazeWindow: true,
  },
  retro: {
    id: "retro",
    name: "Retro",
    layoutFile: "retro.json",
    baseTheme: "retro",
    supportsWazeWindow: true,
  },
  sport_plus: {
    id: "sport_plus",
    name: "Sport Plus",
    layoutFile: "sport_plus.json",
    baseTheme: "sport_plus",
    supportsWazeWindow: true,
  },
  track: {
    id: "track",
    name: "Track",
    layoutFile: "track.json",
    baseTheme: "track",
    supportsWazeWindow: true,
  },
};

export function getLayoutConfig(themeId) {
  if (!themeId) return LAYOUTS["alpina2.0"];
  const normalized = String(themeId).toLowerCase() === "eco" ? "alpina2.0" : String(themeId);
  return LAYOUTS[normalized] || LAYOUTS["alpina2.0"];
}
