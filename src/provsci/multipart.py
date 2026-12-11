"""Stdlib multipart/form-data parser (Python 3.9–3.13+, no ``cgi``).

Python 3.13 removed the ``cgi`` module. The product upload API still needs to
read a single file field (and optional text fields) from multipart POSTs.
"""

from __future__ import annotations

import io
import re
from dataclasses import dataclass
from email.parser import BytesParser
from email.policy import HTTP
from typing import Mapping


@dataclass
class FormField:
    """One multipart form field, mirroring the bits of cgi.FieldStorage we used."""

    name: str
    filename: str | None = None
    value: str = ""
    file: io.BytesIO | None = None


_NAME_RE = re.compile(r'\bname="([^"]*)"', re.IGNORECASE)
_FILENAME_RE = re.compile(r'\bfilename="([^"]*)"', re.IGNORECASE)


def parse_multipart(
    body: bytes,
    content_type: str,
) -> dict[str, FormField]:
    """Parse a multipart body into a name → :class:`FormField` mapping.

    *content_type* must be the raw ``Content-Type`` header value, including the
    ``boundary=`` parameter.
    """
    if "multipart/form-data" not in content_type.casefold():
        raise ValueError("expected multipart/form-data")
    message = BytesParser(policy=HTTP).parsebytes(
        f"Content-Type: {content_type}\r\nMIME-Version: 1.0\r\n\r\n".encode("utf-8") + body
    )
    fields: dict[str, FormField] = {}
    if not message.is_multipart():
        return fields
    for part in message.iter_parts():
        disposition = part.get("Content-Disposition", "")
        name_match = _NAME_RE.search(disposition)
        if not name_match:
            continue
        name = name_match.group(1)
        filename_match = _FILENAME_RE.search(disposition)
        payload = part.get_payload(decode=True)
        if payload is None:
            raw = part.get_payload()
            payload = raw.encode("utf-8") if isinstance(raw, str) else b""
        if not isinstance(payload, (bytes, bytearray)):
            payload = bytes(payload)
        if filename_match is not None:
            fields[name] = FormField(
                name=name,
                filename=filename_match.group(1),
                file=io.BytesIO(payload),
            )
        else:
            charset = part.get_content_charset() or "utf-8"
            try:
                text = payload.decode(charset)
            except LookupError:
                text = payload.decode("utf-8", errors="replace")
            fields[name] = FormField(name=name, value=text)
    return fields


def parse_multipart_from_request(
    rfile,
    headers: Mapping[str, str],
    content_length: int,
) -> dict[str, FormField]:
    """Read *content_length* bytes from *rfile* and parse as multipart."""
    if content_length <= 0:
        raise ValueError("empty multipart body")
    body = rfile.read(content_length)
    if len(body) != content_length:
        raise ValueError("incomplete multipart body")
    content_type = headers.get("Content-Type") or headers.get("content-type") or ""
    return parse_multipart(body, content_type)
