"""Backup scheduling and execution."""

from __future__ import annotations

import json
import os
import shutil
import threading
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from core.storage import Storage


@dataclass
class BackupManager:
    storage: Storage
    timer: Optional[threading.Timer] = None

    def backup_now(self, destination_dir: Optional[str] = None) -> str:
        settings = self.storage.load_settings()
        destination = destination_dir or os.path.join(self.storage.base_dir, "backups")
        os.makedirs(destination, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_base = os.path.join(destination, f"backup_{timestamp}")
        data_files = ["data.json", "settings.json", "suggestions.json"]
        temp_dir = os.path.join(destination, f"temp_{timestamp}")
        os.makedirs(temp_dir, exist_ok=True)
        for name in data_files:
            source = self.storage._path(name)
            if os.path.exists(source):
                shutil.copy2(source, os.path.join(temp_dir, name))
        metadata = {
            "created_at": timestamp,
            "backup_interval_minutes": settings.get("backup_interval_minutes"),
        }
        with open(os.path.join(temp_dir, "metadata.json"), "w", encoding="utf-8") as handle:
            json.dump(metadata, handle, indent=2)
        archive_path = shutil.make_archive(archive_base, "zip", temp_dir)
        shutil.rmtree(temp_dir, ignore_errors=True)
        return archive_path

    def schedule_backup(self, interval_minutes: int, callback=None) -> None:
        if self.timer:
            self.timer.cancel()
        if interval_minutes <= 0:
            return

        def _run():
            archive = self.backup_now()
            if callback:
                callback(archive)
            self.schedule_backup(interval_minutes, callback)

        self.timer = threading.Timer(interval_minutes * 60, _run)
        self.timer.daemon = True
        self.timer.start()
