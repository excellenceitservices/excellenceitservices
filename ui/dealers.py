"""Dealers module."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from core.suggestions import SuggestionEngine


class DealersView(ttk.Frame):
    def __init__(self, parent: tk.Widget, theme: dict, suggestions: SuggestionEngine) -> None:
        super().__init__(parent)
        self.configure(style="TFrame")
        self.theme = theme
        self.suggestions = suggestions

        tk.Label(
            self,
            text="Dealer Directory",
            font=("Segoe UI", 16, "bold"),
            bg=theme["bg"],
            fg=theme["fg"],
            padx=24,
            pady=12,
        ).pack(anchor="w")

        form = tk.Frame(self, bg=theme["bg"], padx=24, pady=8)
        form.pack(fill="x")

        tk.Label(form, text="Dealer Name", bg=theme["bg"], fg=theme["fg"], font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w")
        self.dealer_entry = tk.Entry(form, width=36)
        self.dealer_entry.grid(row=1, column=0, sticky="w", pady=(4, 8))
        self.dealer_entry.bind("<KeyRelease>", self._update_suggestions)

        self.suggestion_list = tk.Listbox(form, height=4, width=36)
        self.suggestion_list.grid(row=2, column=0, sticky="w")
        self.suggestion_list.bind("<<ListboxSelect>>", self._select_suggestion)

        tk.Button(
            form,
            text="Save Dealer",
            bg=theme["accent"],
            fg="white",
            relief="flat",
            command=self._save_dealer,
        ).grid(row=3, column=0, sticky="w", pady=10)

        summary = tk.Label(
            form,
            text="Quick tip: Newly saved dealers will be prioritized in autocomplete suggestions.",
            bg=theme["bg"],
            fg=theme["fg"],
            font=("Segoe UI", 9),
        )
        summary.grid(row=4, column=0, sticky="w", pady=(8, 0))

    def _update_suggestions(self, event=None) -> None:
        prefix = self.dealer_entry.get()
        items = self.suggestions.suggest_dealers(prefix)
        self.suggestion_list.delete(0, tk.END)
        for item in items:
            self.suggestion_list.insert(tk.END, item)

    def _select_suggestion(self, event=None) -> None:
        selection = self.suggestion_list.curselection()
        if selection:
            self.dealer_entry.delete(0, tk.END)
            self.dealer_entry.insert(0, self.suggestion_list.get(selection[0]))

    def _save_dealer(self) -> None:
        name = self.dealer_entry.get().strip()
        if not name:
            return
        self.suggestions.record_dealer(name)
        self.dealer_entry.delete(0, tk.END)
        self._update_suggestions()
