"""Suggestion/autocomplete engine."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from core.storage import Storage


@dataclass
class SuggestionEngine:
    storage: Storage

    def suggest_dealers(self, prefix: str) -> List[str]:
        return self.storage.get_suggestions("dealers", prefix)

    def suggest_customers(self, prefix: str) -> List[str]:
        return self.storage.get_suggestions("customers", prefix)

    def suggest_items(self, prefix: str) -> List[str]:
        return self.storage.get_suggestions("items", prefix)

    def record_dealer(self, name: str) -> None:
        self.storage.update_suggestion("dealers", name)

    def record_customer(self, name: str) -> None:
        self.storage.update_suggestion("customers", name)

    def record_item(self, name: str) -> None:
        self.storage.update_suggestion("items", name)
