"""Pure-Python file watcher for DocuMark-CLI (no external dependencies)."""

import os
import time
import threading


class FileWatcher:
    """Watch files/directories for changes and trigger callbacks.

    Uses polling to avoid external dependencies.
    """

    def __init__(self, paths: list[str], callback, interval: float = 1.0):
        """Initialize watcher.

        Args:
            paths: List of file or directory paths to watch.
            callback: Function called with (event_type, file_path) on change.
            interval: Polling interval in seconds.
        """
        self.paths = paths
        self.callback = callback
        self.interval = interval
        self._mtime_cache: dict[str, float] = {}
        self._running = False
        self._thread: threading.Thread | None = None

    def start(self):
        """Start watching in a background thread."""
        self._build_cache()
        self._running = True
        self._thread = threading.Thread(target=self._poll_loop, daemon=True)
        self._thread.start()

    def stop(self):
        """Stop watching."""
        self._running = False
        if self._thread:
            self._thread.join(timeout=3)

    def _build_cache(self):
        """Build initial mtime cache."""
        for path in self.paths:
            if os.path.isfile(path):
                self._mtime_cache[path] = os.path.getmtime(path)
            elif os.path.isdir(path):
                for dirpath, _, filenames in os.walk(path):
                    for f in filenames:
                        full = os.path.join(dirpath, f)
                        try:
                            self._mtime_cache[full] = os.path.getmtime(full)
                        except OSError:
                            pass

    def _poll_loop(self):
        """Poll for file changes."""
        while self._running:
            time.sleep(self.interval)
            for path in self.paths:
                if os.path.isfile(path):
                    self._check_file(path)
                elif os.path.isdir(path):
                    self._check_directory(path)

    def _check_file(self, file_path: str):
        """Check single file for changes."""
        try:
            current_mtime = os.path.getmtime(file_path)
            cached = self._mtime_cache.get(file_path)
            if cached is None:
                self._mtime_cache[file_path] = current_mtime
                self.callback("created", file_path)
            elif current_mtime != cached:
                self._mtime_cache[file_path] = current_mtime
                self.callback("modified", file_path)
        except OSError:
            if file_path in self._mtime_cache:
                del self._mtime_cache[file_path]
                self.callback("deleted", file_path)

    def _check_directory(self, dir_path: str):
        """Check directory for new/deleted files."""
        current_files = set()
        for dirpath, _, filenames in os.walk(dir_path):
            for f in filenames:
                full = os.path.join(dirpath, f)
                current_files.add(full)
                self._check_file(full)

        # Check for deleted files
        for cached in list(self._mtime_cache.keys()):
            if cached not in current_files and cached.startswith(dir_path):
                del self._mtime_cache[cached]
                self.callback("deleted", cached)