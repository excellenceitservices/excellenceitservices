"""Settings module."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from core.themes import THEMES


class SettingsView(ttk.Frame):
    def __init__(self, parent: tk.Widget, theme: dict, settings: dict, on_theme_change, on_backup_interval) -> None:
        super().__init__(parent)
        self.configure(style="TFrame")
        self.theme = theme
        self.settings = settings
        self.on_theme_change = on_theme_change
        self.on_backup_interval = on_backup_interval

        tk.Label(
            self,
            text="Settings",
            font=("Segoe UI", 16, "bold"),
            bg=theme["bg"],
            fg=theme["fg"],
            padx=24,
            pady=12,
        ).pack(anchor="w")

        panel = tk.Frame(self, bg=theme["bg"], padx=24, pady=8)
        panel.pack(fill="x")

        tk.Label(panel, text="Theme", bg=theme["bg"], fg=theme["fg"], font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w")
        theme_values = [theme["name"] for theme in THEMES]
        self.theme_combo = ttk.Combobox(panel, values=theme_values, width=36, state="readonly")
        self.theme_combo.grid(row=1, column=0, sticky="w", pady=6)
        self.theme_combo.set(self.settings.get("selected_theme", theme_values[0]))
        self.theme_combo.bind("<<ComboboxSelected>>", self._theme_selected)

        tk.Label(panel, text="Backup Interval (minutes)", bg=theme["bg"], fg=theme["fg"], font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w", pady=(12, 0))
        self.interval_entry = tk.Entry(panel, width=12)
        self.interval_entry.grid(row=3, column=0, sticky="w", pady=4)
        self.interval_entry.insert(0, str(self.settings.get("backup_interval_minutes", 60)))

        tk.Button(
            panel,
            text="Save Preferences",
            bg=theme["accent"],
            fg="white",
            relief="flat",
            command=self._save,
        ).grid(row=4, column=0, sticky="w", pady=10)

        self.status = tk.Label(panel, text="", bg=theme["bg"], fg=theme["accent"], font=("Segoe UI", 9))
        self.status.grid(row=5, column=0, sticky="w")

    def _theme_selected(self, event=None) -> None:
        theme_name = self.theme_combo.get()
        self.on_theme_change(theme_name)

    def _save(self) -> None:
        try:
            minutes = int(self.interval_entry.get())
        except ValueError:
            self.status.config(text="Enter a valid number for backup interval.")
            return
        self.on_backup_interval(minutes)
        self.status.config(text="Preferences saved.")
