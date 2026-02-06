"""Search & Report module."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class SearchReportView(ttk.Frame):
    def __init__(self, parent: tk.Widget, theme: dict) -> None:
        super().__init__(parent)
        self.configure(style="TFrame")

        tk.Label(
            self,
            text="Search & Report",
            font=("Segoe UI", 16, "bold"),
            bg=theme["bg"],
            fg=theme["fg"],
            padx=24,
            pady=12,
        ).pack(anchor="w")

        panel = tk.Frame(self, bg=theme["bg"], padx=24, pady=8)
        panel.pack(fill="both", expand=True)

        tk.Label(panel, text="Quick Search", bg=theme["bg"], fg=theme["fg"], font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w")
        tk.Entry(panel, width=40).grid(row=1, column=0, sticky="w", pady=8)

        tk.Label(panel, text="Report Type", bg=theme["bg"], fg=theme["fg"], font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w", pady=(16, 0))
        combo = ttk.Combobox(panel, values=["Weekly Summary", "Dealer Performance", "Payment Aging", "Inventory Movement"], width=37)
        combo.grid(row=3, column=0, sticky="w")
        combo.set("Weekly Summary")

        tk.Button(
            panel,
            text="Generate Report",
            bg=theme["accent"],
            fg="white",
            relief="flat",
        ).grid(row=4, column=0, sticky="w", pady=12)

        output = tk.Label(
            panel,
            text="Reports will appear here with actionable insights and export options.",
            bg=theme["bg"],
            fg=theme["fg"],
            font=("Segoe UI", 10),
            wraplength=720,
            justify="left",
            pady=12,
        )
        output.grid(row=5, column=0, sticky="w")
