"""Main window and navigation."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from core.backup import BackupManager
from core.storage import Storage
from core.suggestions import SuggestionEngine
from core.themes import THEMES, get_theme_by_name
from ui.backup_restore import BackupRestoreView
from ui.dashboard import DashboardView
from ui.dealer_payment import DealerPaymentView
from ui.dealers import DealersView
from ui.search_report import SearchReportView
from ui.settings import SettingsView


class MainWindow(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Excellence IT Services - Dealer Management Suite")
        self.geometry("1200x720")
        self.minsize(1024, 640)

        self.storage = Storage()
        self.settings = self.storage.load_settings()
        self.suggestions = SuggestionEngine(self.storage)
        self.backup_manager = BackupManager(self.storage)

        self.style = ttk.Style(self)
        self._apply_theme(self.settings.get("selected_theme", THEMES[0]["name"]))

        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        self.sidebar = tk.Frame(self, width=220, bg=self.theme["bg"], highlightbackground=self.theme["accent"], highlightthickness=1)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.main_area = tk.Frame(self, bg=self.theme["bg"])
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.rowconfigure(1, weight=1)
        self.main_area.columnconfigure(0, weight=1)

        self._build_header()
        self._build_sidebar()
        self._build_views()
        self.show_view("Dashboard")

        interval = self.settings.get("backup_interval_minutes", 60)
        self.backup_manager.schedule_backup(interval, callback=self._on_scheduled_backup)

    def _build_header(self) -> None:
        header = tk.Frame(self.main_area, bg=self.theme["bg"], padx=24, pady=16)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)

        title = tk.Label(
            header,
            text="Dealer Operations Command Center",
            font=("Segoe UI", 20, "bold"),
            bg=self.theme["bg"],
            fg=self.theme["fg"],
        )
        title.grid(row=0, column=0, sticky="w")

        subtitle = tk.Label(
            header,
            text="Excellence IT Services | Unified tracking for inventory, payments, and insights",
            font=("Segoe UI", 11),
            bg=self.theme["bg"],
            fg=self.theme["accent"],
        )
        subtitle.grid(row=1, column=0, sticky="w", pady=(4, 0))

    def _build_sidebar(self) -> None:
        tk.Label(
            self.sidebar,
            text="Excellence IT Services",
            font=("Segoe UI", 14, "bold"),
            bg=self.theme["bg"],
            fg=self.theme["fg"],
            padx=16,
            pady=16,
        ).pack(anchor="w")

        for name in [
            "Dashboard",
            "Dealers",
            "Dealer Payment",
            "Search & Report",
            "Backup & Restore",
            "Settings",
        ]:
            button = tk.Button(
                self.sidebar,
                text=name,
                bg=self.theme["accent"],
                fg="white",
                activebackground=self.theme["fg"],
                relief="flat",
                padx=16,
                pady=10,
                command=lambda n=name: self.show_view(n),
            )
            button.pack(fill="x", padx=16, pady=6)

        footer = tk.Label(
            self.sidebar,
            text="Support: support@excellenceitservices.com",
            font=("Segoe UI", 9),
            bg=self.theme["bg"],
            fg=self.theme["fg"],
            wraplength=180,
            justify="left",
            padx=16,
            pady=12,
        )
        footer.pack(side="bottom", anchor="w")

    def _build_views(self) -> None:
        self.views = {
            "Dashboard": DashboardView(self.main_area, self.theme),
            "Dealers": DealersView(self.main_area, self.theme, self.suggestions),
            "Dealer Payment": DealerPaymentView(self.main_area, self.theme, self.suggestions),
            "Search & Report": SearchReportView(self.main_area, self.theme),
            "Backup & Restore": BackupRestoreView(self.main_area, self.theme, self.backup_manager),
            "Settings": SettingsView(self.main_area, self.theme, self.settings, self._on_theme_change, self._on_backup_interval),
        }
        for view in self.views.values():
            view.grid(row=1, column=0, sticky="nsew")

    def show_view(self, name: str) -> None:
        for view_name, view in self.views.items():
            view.grid_remove()
            if view_name == name:
                view.grid()

    def _apply_theme(self, theme_name: str) -> None:
        theme = get_theme_by_name(theme_name)
        self.theme = theme["palette"]
        self.style.theme_use("default")
        self.style.configure("TFrame", background=self.theme["bg"])
        self.style.configure("TLabel", background=self.theme["bg"], foreground=self.theme["fg"])
        self.style.configure("TButton", background=self.theme["accent"], foreground="white")
        self.configure(bg=self.theme["bg"])

    def _on_theme_change(self, theme_name: str) -> None:
        self.settings["selected_theme"] = theme_name
        self.storage.save_settings(self.settings)
        self._apply_theme(theme_name)
        self.sidebar.destroy()
        self.main_area.destroy()
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        self.sidebar = tk.Frame(self, width=220, bg=self.theme["bg"], highlightbackground=self.theme["accent"], highlightthickness=1)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.main_area = tk.Frame(self, bg=self.theme["bg"])
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.rowconfigure(1, weight=1)
        self.main_area.columnconfigure(0, weight=1)
        self._build_header()
        self._build_sidebar()
        self._build_views()
        self.show_view("Settings")

    def _on_backup_interval(self, minutes: int) -> None:
        self.settings["backup_interval_minutes"] = minutes
        self.storage.save_settings(self.settings)
        self.backup_manager.schedule_backup(minutes, callback=self._on_scheduled_backup)

    def _on_scheduled_backup(self, archive_path: str) -> None:
        view = self.views.get("Backup & Restore")
        if view:
            view.update_last_backup(archive_path)
