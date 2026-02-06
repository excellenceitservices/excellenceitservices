"""Dealer payment module."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from core.suggestions import SuggestionEngine


class DealerPaymentView(ttk.Frame):
    def __init__(self, parent: tk.Widget, theme: dict, suggestions: SuggestionEngine) -> None:
        super().__init__(parent)
        self.configure(style="TFrame")
        self.theme = theme
        self.suggestions = suggestions

        tk.Label(
            self,
            text="Dealer Payment Intake",
            font=("Segoe UI", 16, "bold"),
            bg=theme["bg"],
            fg=theme["fg"],
            padx=24,
            pady=12,
        ).pack(anchor="w")

        form = tk.Frame(self, bg=theme["bg"], padx=24, pady=8)
        form.pack(fill="x")

        self._build_field(form, "Dealer", 0, self.suggestions.suggest_dealers, self.suggestions.record_dealer)
        self._build_field(form, "Customer", 1, self.suggestions.suggest_customers, self.suggestions.record_customer)
        self._build_field(form, "Item Description", 2, self.suggestions.suggest_items, self.suggestions.record_item)

        tk.Label(form, text="Amount", bg=theme["bg"], fg=theme["fg"], font=("Segoe UI", 10)).grid(row=3, column=0, sticky="w", pady=(12, 0))
        self.amount_entry = tk.Entry(form, width=24)
        self.amount_entry.grid(row=4, column=0, sticky="w")

        tk.Button(
            form,
            text="Record Payment",
            bg=theme["accent"],
            fg="white",
            relief="flat",
            command=self._record_payment,
        ).grid(row=5, column=0, sticky="w", pady=12)

        self.status = tk.Label(form, text="", bg=theme["bg"], fg=theme["accent"], font=("Segoe UI", 9))
        self.status.grid(row=6, column=0, sticky="w")

    def _build_field(self, parent, label, row, suggest_fn, record_fn):
        tk.Label(parent, text=label, bg=self.theme["bg"], fg=self.theme["fg"], font=("Segoe UI", 10)).grid(row=row * 2, column=0, sticky="w", pady=(12 if row else 0, 0))
        entry = tk.Entry(parent, width=36)
        entry.grid(row=row * 2 + 1, column=0, sticky="w")
        listbox = tk.Listbox(parent, height=3, width=36)
        listbox.grid(row=row * 2 + 1, column=1, sticky="w", padx=12)

        def update_suggestions(event=None):
            items = suggest_fn(entry.get())
            listbox.delete(0, tk.END)
            for item in items:
                listbox.insert(tk.END, item)

        def select_suggestion(event=None):
            selection = listbox.curselection()
            if selection:
                entry.delete(0, tk.END)
                entry.insert(0, listbox.get(selection[0]))

        entry.bind("<KeyRelease>", update_suggestions)
        listbox.bind("<<ListboxSelect>>", select_suggestion)

        entry.record_fn = record_fn
        entry.update_suggestions = update_suggestions

        if not hasattr(self, "_entries"):
            self._entries = []
        self._entries.append(entry)

    def _record_payment(self) -> None:
        if not hasattr(self, "_entries"):
            return
        for entry in self._entries:
            entry.record_fn(entry.get().strip())
            entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        for entry in self._entries:
            entry.update_suggestions()
        self.status.config(text="Payment recorded and suggestions updated.")
