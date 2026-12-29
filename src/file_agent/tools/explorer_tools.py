from langchain_core.tools import tool

from file_agent.services.filesystem_service import (
    FileSystemService
)

service = FileSystemService()


@tool
def list_directory(path: str = ".") -> list:
    """List files and folders in an authorized directory."""

    return service.list_directory(path)


@tool
def get_file_info(path: str) -> dict:
    """Retrieve metadata for an authorized file."""

    return service.get_file_info(path)


@tool
def get_directory_size(path: str = ".") -> dict:
    """Calculate the total size and file count of a folder, including subfolders."""

    return service.get_directory_size(path)


def get_directory_tree(path: str = ".", max_depth: int = 3, max_entries: int = 500) -> str:
    """Generate a text tree of a directory's structure down to max_depth levels."""
    return service.get_directory_tree(path,max_depth,max_entries)
    