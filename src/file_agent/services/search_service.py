import fnmatch
import hashlib
import heapq
import os
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from ..security.path_validator import (ROOT,validate_path)

class SearchService:
    
    def search_files(self, query: str, path: str = ".", limit: int = 50) -> list:
        pattern = query.lower()
        if not any(c in pattern for c in "*?["):
            pattern = f"*{pattern}*"
        results = []
        for file, stat in self._walk_files(path):
            if len(results) >= limit:
                break
            if fnmatch.fnmatch(file.name.lower(), pattern):
                results.append(self._info(file, stat))
        return results
    
    def find_large_files(self,path:str=".",min_size_mb: float = 100, limit: int = 20)->list:
        matches = (x for x in self._walk_files(path) if x[1].st_size >= min_size_mb * 1024**2)
        top = heapq.nlargest(limit, matches, key=lambda x: x[1].st_size)
        return [self._info(f, s) for f, s in top]
    
    
    def find_recent_files(self,path: str = ".", days: float = 7, limit: int = 20):
        cutoff = time.time() - days * 86400
        matches = (x for x in self._walk_files(path) if x[1].st_mtime >= cutoff)
        top = heapq.nlargest(limit, matches, key=lambda x: x[1].st_mtime)
        return [self._info(f, s) for f, s in top]
    
    
    def find_files_by_extension(self, extension: str, path: str = ".", limit: int = 100) -> list:
        suffix = "." + extension.lower().lstrip("*.")
        results = []
        for file, stat in self._walk_files(path):
            if len(results) >= limit:
                break
            if file.name.lower().endswith(suffix):
                results.append(self._info(file, stat))
        return results
    
    
    def find_empty_folders(self,path: str = ".", limit: int = 100)->list:
        
        results = []
        for current, dirs, files in os.walk(self._resolve_dir(path), onerror=None):
            if len(results) >= limit:
                break
            if not dirs and not files:
                results.append(current)
        return results
    
    
    
    @staticmethod
    def _hash(path: Path) -> str:
        digest = hashlib.sha256()
        with path.open("rb") as f:
            while chunk := f.read(1024 * 1024):
                digest.update(chunk)
        return digest.hexdigest()

    def find_duplicate_files(self, path: str = ".", limit: int = 50) -> list:
        by_size = defaultdict(list)
        for file, stat in self._walk_files(path):
            if stat.st_size > 0:
                by_size[stat.st_size].append(file)

        groups = []
        # Largest first; only files with equal size need hashing.
        for size in sorted(by_size, reverse=True):
            if len(by_size[size]) < 2:
                continue
            by_hash = defaultdict(list)
            for file in by_size[size]:
                try:
                    by_hash[self._hash(file)].append(str(file))
                except OSError:
                    continue
            for files in by_hash.values():
                if len(files) > 1:
                    groups.append({"size_bytes": size, "files": files})
            if len(groups) >= limit:
                break
        return groups[:limit]