from langchain_core.tools import tool


from file_agent.services.search_service import (
    SearchService    
)

service = SearchService()


@tool
def search_files(query: str, path: str = ".", limit: int = 50) -> list:
    """Find files by name, including subfolders. The query is a case-insensitive
    part of the name (e.g. 'report') or a wildcard pattern (e.g. 'report_*.pdf')."""

    return service.search_files(query, path, limit)

@tool
def find_large_files(path:str=".",min_size_mb: float = 100, limit: int = 20)->list:
    """Find storage-heavy files of at least min_size_mb, largest first."""
    
    return service.find_large_files(path,min_size_mb,limit)


@tool
def find_recent_files(path: str = ".", days: float = 7, limit: int = 20)->list:
    """Find files modified within the last given number of days, newest first."""
    return service.find_recent_files(path, days, limit)

@tool 
def find_files_by_extension(extension: str, path: str = ".", limit: int = 100) -> list:
    """Find files of one type by extension, e.g. 'pdf' or '.py'. '.etc'"""
    
    return service.find_files_by_extension


@tool
def find_empty_folders(path: str = ".", limit: int = 100)->list:
    """Identify directories that contain no files or folders."""
    
    return find_empty_folders(path,limit)



@tool
def find_duplicate_files(path: str = ".", limit: int = 50)->list:
    """Identify groups of files with identical content."""
    
    return service.find_duplicate_files(path,limit)
    
