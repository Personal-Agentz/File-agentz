from pathlib import Path

ROOT = (Path(__file__).resolve().parent / "FileAgentSandbox")
ROOT.mkdir(parents=True, exist_ok=True)
ROOT = ROOT.resolve(strict=True)


def validate_path(relative_path: str) -> Path:

    requested = Path(relative_path)

    if requested.anchor or ":" in relative_path:
        raise PermissionError("Invalid path")

    resolved = (ROOT / requested).resolve(strict=True)

    if not resolved.is_relative_to(ROOT):
        raise PermissionError("Access denied")

    return resolved