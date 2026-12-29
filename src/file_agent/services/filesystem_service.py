from datetime import datetime
from itertools import islice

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