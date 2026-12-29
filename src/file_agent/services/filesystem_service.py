from datetime import datetime
from itertools import islice
from pathlib import Path

from ..security.path_validator import (ROOT,validate_path)




class FileSystemService:

    def list_directory(self, path: str = "."):

        directory = validate_path(path)

        if not directory.is_dir():
            raise ValueError("Not a directory")

        results = []

        for item in islice(directory.iterdir(), 100):

            if item.is_symlink():
                continue

            safe_item = validate_path(
                str(directory.relative_to(ROOT) / item.name)
            )

            results.append({
                "name": safe_item.name,
                "type": (
                    "directory"
                    if safe_item.is_dir()
                    else "file"
                )
            })

        return results

    def get_file_info(self, path: str):

        file = validate_path(path)

        if not file.is_file():
            raise ValueError("Not a file")

        stats = file.stat()

        return {
            "name": file.name,
            "extension": file.suffix,
            "size_bytes": stats.st_size,
            "modified": datetime.fromtimestamp(
                stats.st_mtime
            ).isoformat()
        }
        
    def get_directory_size(self, path: str = ".") -> dict:
        total = count = 0
        for _, stat in self._walk_files(path):
            total += stat.st_size
            count += 1
        return {
            "path": str(self._resolve(path)),
            "size_bytes": total,
            "size_mb": round(total / 1024**2, 2),
            "file_count": count,
        }
        
        
    def get_directory_tree(self, path: str = ".", max_depth: int = 3, max_entries: int = 500) -> str:
        root = self._resolve_dir(path)
        lines = [f"{root.name}/"]

        def walk(folder: Path, prefix: str, depth: int):
            if depth > max_depth or len(lines) > max_entries:
                return
            try:
                entries = sorted(folder.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
            except OSError:
                lines.append(f"{prefix}[unreadable]")
                return
            for i, entry in enumerate(entries):
                if len(lines) > max_entries:
                    lines.append(f"{prefix}... (truncated)")
                    return
                last = i == len(entries) - 1
                is_dir = entry.is_dir() and not entry.is_symlink()
                lines.append(f"{prefix}{'└── ' if last else '├── '}{entry.name}{'/' if is_dir else ''}")
                if is_dir:
                    walk(entry, prefix + ("    " if last else "│   "), depth + 1)

        walk(root, "", 1)
        return "\n".join(lines)