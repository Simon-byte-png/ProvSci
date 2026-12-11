"""Resolve bundled demo documents and product-workbench web assets."""

from __future__ import annotations

import os
from pathlib import Path

_PACKAGE_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _PACKAGE_DIR.parents[1]


def resolve_web_root() -> Path:
    """Locate the directory that contains ``product_workspace.html``.

    Search order:
    1. ``PROVSCI_WEB_ROOT``
    2. packaged ``provsci/web/`` (wheel / non-editable install)
    3. repository ``web/`` (source checkout / editable install)
    4. ``./web`` relative to the current working directory
    """
    env = os.environ.get("PROVSCI_WEB_ROOT")
    if env:
        path = Path(env).expanduser().resolve()
        if (path / "product_workspace.html").is_file():
            return path
        raise FileNotFoundError(f"PROVSCI_WEB_ROOT has no product_workspace.html: {path}")
    # Prefer the repo-root web/ during development; fall back to packaged data
    # after a non-editable install (when repo-root web/ is absent).
    candidates = (
        _REPO_ROOT / "web",
        _PACKAGE_DIR / "web",
        Path.cwd() / "web",
    )
    for path in candidates:
        if (path / "product_workspace.html").is_file():
            return path.resolve()
    raise FileNotFoundError(
        "product_workspace.html not found; set PROVSCI_WEB_ROOT or install package data"
    )


def resolve_demo_input() -> Path:
    """Locate the built-in generic-results demo document."""
    env = os.environ.get("PROVSCI_DEMO_INPUT")
    if env:
        path = Path(env).expanduser().resolve()
        if path.is_file():
            return path
        raise FileNotFoundError(f"PROVSCI_DEMO_INPUT is not a file: {path}")
    candidates = (
        _REPO_ROOT / "examples" / "documents" / "generic_results_demo.json",
        _PACKAGE_DIR / "examples" / "generic_results_demo.json",
        Path.cwd() / "examples" / "documents" / "generic_results_demo.json",
    )
    for path in candidates:
        if path.is_file():
            return path.resolve()
    raise FileNotFoundError(
        "generic_results_demo.json not found; set PROVSCI_DEMO_INPUT or run from the repository"
    )


def resolve_work_root() -> Path:
    """Directory for ephemeral product uploads (ignored by git when under repo)."""
    env = os.environ.get("PROVSCI_WORK_ROOT")
    if env:
        path = Path(env).expanduser().resolve()
        path.mkdir(parents=True, exist_ok=True)
        return path
    for root in (_REPO_ROOT, Path.cwd()):
        if (root / "pyproject.toml").is_file() or (root / "src" / "provsci").is_dir():
            path = root / "work" / "product-uploads"
            path.mkdir(parents=True, exist_ok=True)
            return path
    path = Path.cwd() / "work" / "product-uploads"
    path.mkdir(parents=True, exist_ok=True)
    return path
