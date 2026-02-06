"""Dashboard module."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class DashboardView(ttk.Frame):
    def __init__(self, parent: tk.Widget, theme: dict) -> None:
        super().__init__(parent)
        self.configure(style="TFrame")

        header = tk.Label(
            self,
            text="Operational Snapshot",
            font=("Segoe UI", 16, "bold"),
            bg=theme["bg"],
            fg=theme["fg"],
            padx=24,
            pady=12,
        )
        header.pack(anchor="w")

        grid = tk.Frame(self, bg=theme["bg"], padx=24, pady=8)
        grid.pack(fill="both", expand=True)

        cards = [
            ("Active Dealers", "128"),
            ("Outstanding Payments", "$42,500"),
            ("Items in Motion", "845"),
            ("Weekly Revenue", "$92,300"),
        ]

        for idx, (title, value) in enumerate(cards):
            card = tk.Frame(grid, bg="white", highlightbackground=theme["accent"], highlightthickness=1, padx=16, pady=12)
            card.grid(row=idx // 2, column=idx % 2, padx=12, pady=12, sticky="nsew")
            grid.columnconfigure(idx % 2, weight=1)

            tk.Label(card, text=title, font=("Segoe UI", 11), bg="white", fg=theme["fg"]).pack(anchor="w")
            tk.Label(card, text=value, font=("Segoe UI", 20, "bold"), bg="white", fg=theme["accent"]).pack(anchor="w")

        insights = tk.Label(
            grid,
            text="Highlights: Payment collection is on track, with 12 new dealer accounts added this week.",
            font=("Segoe UI", 10),
            bg=theme["bg"],
            fg=theme["fg"],
            wraplength=720,
            justify="left",
            pady=16,
        )
        insights.grid(row=2, column=0, columnspan=2, sticky="w")
