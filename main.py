"""Entry point for 'World's Worst Alarm Clock: Wake the Cat' visual bounty."""

from __future__ import annotations

import os
from pathlib import Path
import struct
import sys

ASSET_NAME = "alarm-cat.png"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1024 * 1024
MAX_DIMENSION = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_IEND_CHUNK = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def resolve_asset_path() -> Path:
    """Locate the bundled artwork relative to this script, never cwd."""
    return Path(__file__).resolve().parent / ASSET_NAME


def resolve_output_dir() -> Path:
    """Respect MAKEFUN_OUTPUT_DIR, else /output when present, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    default_grader_dir = Path("/output")
    if default_grader_dir.is_dir():
        return default_grader_dir
    return Path.cwd() / "output"


def validate_png(payload: bytes) -> tuple[int, int]:
    """Verify intact PNG header, dimensions <= 1024, trailer, and size <= 1 MiB."""
    if not payload:
        raise ValueError("asset payload is empty")
    if len(payload) > MAX_BYTES:
        raise ValueError(f"asset exceeds {MAX_BYTES} bytes ({len(payload)} bytes)")
    if len(payload) < 33 or not payload.startswith(PNG_SIGNATURE):
        raise ValueError("asset does not start with a valid PNG signature")
    if payload[12:16] != b"IHDR":
        raise ValueError("missing PNG IHDR chunk")
    width, height = struct.unpack(">II", payload[16:24])
    if width < 1 or height < 1 or width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(f"invalid PNG dimensions {width}x{height} (max {MAX_DIMENSION})")
    if not payload.endswith(PNG_IEND_CHUNK):
        raise ValueError("missing PNG IEND trailer")
    return width, height


def write_atomic(output_path: Path, payload: bytes) -> None:
    """Write payload atomically inside the output directory."""
    tmp_path = output_path.with_name(f".{output_path.name}.tmp.{os.getpid()}")
    try:
        tmp_path.write_bytes(payload)
        os.replace(tmp_path, output_path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


def main() -> int:
    asset_path = resolve_asset_path()
    if not asset_path.is_file():
        print(f"error: asset not found at {asset_path}", file=sys.stderr)
        return 1

    payload = asset_path.read_bytes()
    try:
        width, height = validate_png(payload)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_NAME

    write_atomic(output_path, payload)
    written_size = output_path.stat().st_size
    if written_size != len(payload):
        print(
            f"error: size mismatch after write ({written_size} != {len(payload)})",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {output_path} ({width}x{height} PNG, {written_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
