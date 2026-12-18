"""Entrypoint for the 'World's Worst Alarm Clock: Wake the Cat' visual bounty."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import struct
import sys
import zlib

ASSET_FILENAME = "alarm-cat.png"
OUTPUT_FILENAME = "entry.png"
MAX_FILE_BYTES = 1024 * 1024
MAX_DIMENSION = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_IEND_CHUNK = b"\x00\x00\x00\x00IEND\xaeB`\x82"
VALID_BIT_DEPTHS = {1, 2, 4, 8, 16}
VALID_COLOR_TYPES = {0, 2, 3, 4, 6}


def get_asset_path() -> Path:
    """Resolve the bundled artwork relative to this script rather than cwd."""
    return Path(__file__).resolve().parent / ASSET_FILENAME


def get_output_dir() -> Path:
    """Choose MAKEFUN_OUTPUT_DIR, else /output if present, else ./output."""
    env_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_output:
        return Path(env_output)
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir
    return Path.cwd() / "output"


def inspect_png(data: bytes) -> tuple[int, int]:
    """Validate PNG header, IHDR integrity/CRC, size ceiling, and IEND trailer."""
    size = len(data)
    if size == 0:
        raise ValueError("artwork file is empty")
    if size > MAX_FILE_BYTES:
        raise ValueError(f"artwork exceeds {MAX_FILE_BYTES} bytes ({size} bytes)")
    if size < 33 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork does not have a valid PNG signature")
    ihdr_len = struct.unpack(">I", data[8:12])[0]
    if ihdr_len != 13 or data[12:16] != b"IHDR":
        raise ValueError("artwork has an invalid or missing IHDR chunk")
    expected_crc = struct.unpack(">I", data[29:33])[0]
    actual_crc = zlib.crc32(data[12:29]) & 0xFFFFFFFF
    if actual_crc != expected_crc:
        raise ValueError("artwork failed IHDR CRC-32 verification")
    width, height, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
    if not (1 <= width <= MAX_DIMENSION and 1 <= height <= MAX_DIMENSION):
        raise ValueError(
            f"artwork dimensions {width}x{height} exceed {MAX_DIMENSION}x{MAX_DIMENSION}"
        )
    if bit_depth not in VALID_BIT_DEPTHS or color_type not in VALID_COLOR_TYPES:
        raise ValueError(
            f"unsupported PNG format (bit_depth={bit_depth}, color_type={color_type})"
        )
    if not data.endswith(PNG_IEND_CHUNK):
        raise ValueError("artwork is missing a valid PNG IEND trailer")
    return width, height


def atomic_write(target: Path, data: bytes) -> None:
    """Atomically write bytes into the destination directory."""
    staging = target.with_name(f".{target.name}.{os.getpid()}.tmp")
    try:
        staging.write_bytes(data)
        os.replace(staging, target)
    finally:
        if staging.exists():
            staging.unlink()


def main() -> int:
    asset_path = get_asset_path()
    if not asset_path.is_file():
        print(f"error: bundled artwork not found at {asset_path}", file=sys.stderr)
        return 1

    try:
        payload = asset_path.read_bytes()
        width, height = inspect_png(payload)
    except (OSError, ValueError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1

    output_dir = get_output_dir()
    output_path = output_dir / OUTPUT_FILENAME

    try:
        if not output_dir.exists():
            output_dir.mkdir(parents=True, exist_ok=True)
        atomic_write(output_path, payload)
        written_bytes = output_path.read_bytes()
    except OSError as err:
        print(f"error: failed writing {output_path}: {err}", file=sys.stderr)
        return 1

    if hashlib.sha256(written_bytes).digest() != hashlib.sha256(payload).digest():
        print(f"error: post-write SHA-256 mismatch on {output_path}", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({width}x{height} PNG, {len(written_bytes)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
