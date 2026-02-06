"""Backup & Restore module."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from core.backup import BackupManager


class BackupRestoreView(ttk.Frame):
    def __init__(self, parent: tk.Widget, theme: dict, backup_manager: BackupManager) -> None:
        super().__init__(parent)
        self.configure(style="TFrame")
        self.backup_manager = backup_manager
        self.theme = theme

        tk.Label(
            self,
            text="Backup & Restore",
            font=("Segoe UI", 16, "bold"),
            bg=theme["bg"],
            fg=theme["fg"],
            padx=24,
            pady=12,
        ).pack(anchor="w")

        panel = tk.Frame(self, bg=theme["bg"], padx=24, pady=8)
        panel.pack(fill="x")

        tk.Label(
            panel,
            text="Scheduled backups keep dealer data safe. Manual backups are available anytime.",
            bg=theme["bg"],
            fg=theme["fg"],
            font=("Segoe UI", 10),
        ).grid(row=0, column=0, sticky="w", columnspan=2)

        tk.Button(
            panel,
            text="Run Backup Now",
            bg=theme["accent"],
            fg="white",
            relief="flat",
            command=self._run_backup,
        ).grid(row=1, column=0, sticky="w", pady=12)

        self.status = tk.Label(panel, text="Last backup: Not started", bg=theme["bg"], fg=theme["fg"], font=("Segoe UI", 9))
        self.status.grid(row=2, column=0, sticky="w")

        restore_label = tk.Label(
            panel,
            text="Restore workflow coming soon. For now, drop a backup archive into the backups folder.",
            bg=theme["bg"],
            fg=theme["fg"],
            font=("Segoe UI", 9),
            wraplength=620,
            justify="left",
        )
        restore_label.grid(row=3, column=0, sticky="w", pady=(12, 0))

    def _run_backup(self) -> None:
        archive = self.backup_manager.backup_now()
        self.update_last_backup(archive)

    def update_last_backup(self, archive_path: str) -> None:
        self.status.config(text=f"Last backup: {archive_path}")
