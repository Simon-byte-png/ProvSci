"""HTTP helpers that keep loopback traffic off system proxies.

Developer machines often set ``http_proxy`` / ``https_proxy`` (Clash, Mihomo,
corporate proxies). urllib's default opener then forwards ``127.0.0.1`` /
``localhost`` requests to the proxy, which commonly returns HTTP 502. Local
product-app and unit-test servers must bypass the proxy explicitly.
"""

from __future__ import annotations

from typing import Any
from urllib.parse import urlparse
from urllib.request import OpenerDirector, ProxyHandler, Request, build_opener
from urllib.request import urlopen as stdlib_urlopen

_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1", "[::1]"})
_DIRECT_OPENER: OpenerDirector | None = None


def is_loopback_url(url: str) -> bool:
    """Return True when *url* targets the local loopback interface."""
    host = (urlparse(url).hostname or "").casefold()
    return host in _LOOPBACK_HOSTS


def _direct_opener() -> OpenerDirector:
    global _DIRECT_OPENER
    if _DIRECT_OPENER is None:
        _DIRECT_OPENER = build_opener(ProxyHandler({}))
    return _DIRECT_OPENER


def urlopen(url: str | Request, timeout: float | None = None, **kwargs: Any):
    """Like :func:`urllib.request.urlopen`, but skip proxies for loopback URLs."""
    target = url.full_url if isinstance(url, Request) else str(url)
    if is_loopback_url(target):
        return _direct_opener().open(url, timeout=timeout)
    return stdlib_urlopen(url, timeout=timeout, **kwargs)
