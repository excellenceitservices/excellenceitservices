"""Persistent storage for data, settings, and suggestions."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from typing import Dict, List


DEFAULT_DATA = {
    "dealers": [],
    "payments": [],
    "reports": [],
}

DEFAULT_SETTINGS = {
    "selected_theme": "Classic Blue",
    "backup_interval_minutes": 60,
}

DEFAULT_SUGGESTIONS = {
    "dealers": ["Evergreen Traders", "Harbor Supplies", "Sunrise Distribution"],
    "customers": ["Ava Patel", "Liam Chen", "Noah Robinson"],
    "items": ["Premium Bearings", "Copper Wiring", "Industrial Pumps"],
}


@dataclass
class Storage:
    base_dir: str = field(default_factory=lambda: os.path.join(os.path.expanduser("~"), ".excellenceitservices"))

    def __post_init__(self) -> None:
        os.makedirs(self.base_dir, exist_ok=True)

    def _path(self, name: str) -> str:
        return os.path.join(self.base_dir, name)

    def _load(self, name: str, default: Dict) -> Dict:
        path = self._path(name)
        if not os.path.exists(path):
            self._save(name, default)
            return default.copy()
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)

    def _save(self, name: str, payload: Dict) -> None:
        path = self._path(name)
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2)

    def load_data(self) -> Dict:
        return self._load("data.json", DEFAULT_DATA)

    def save_data(self, payload: Dict) -> None:
        self._save("data.json", payload)

    def load_settings(self) -> Dict:
        return self._load("settings.json", DEFAULT_SETTINGS)

    def save_settings(self, payload: Dict) -> None:
        self._save("settings.json", payload)

    def load_suggestions(self) -> Dict[str, List[str]]:
        return self._load("suggestions.json", DEFAULT_SUGGESTIONS)

    def save_suggestions(self, payload: Dict[str, List[str]]) -> None:
        self._save("suggestions.json", payload)

    def update_suggestion(self, category: str, value: str) -> None:
        suggestions = self.load_suggestions()
        normalized = value.strip()
        if not normalized:
            return
        entries = suggestions.setdefault(category, [])
        if normalized not in entries:
            entries.insert(0, normalized)
            suggestions[category] = entries[:20]
            self.save_suggestions(suggestions)

    def get_suggestions(self, category: str, prefix: str) -> List[str]:
        suggestions = self.load_suggestions().get(category, [])
        prefix_lower = prefix.lower().strip()
        if not prefix_lower:
            return suggestions[:5]
        return [s for s in suggestions if s.lower().startswith(prefix_lower)][:5]
