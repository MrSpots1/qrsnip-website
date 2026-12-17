#!/usr/bin/env python3
"""Download the release files if necessary, then serve QR Snip locally."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen
import os
import tempfile

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
DOWNLOADS = PUBLIC / "downloads"
RELEASE = "https://github.com/MrSpots1/qrsnip-website/releases/download/v1.0.0"
FILES = ("QRSnip-win-x64.exe", "QRSnip-win-x86.exe", "QRSnip-win-arm64.exe")


def ensure_downloads():
    DOWNLOADS.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        target = DOWNLOADS / name
        if target.is_file() and target.stat().st_size:
            continue
        print(f"Downloading {name}...", flush=True)
        temp_name = None
        try:
            request = Request(f"{RELEASE}/{name}", headers={"User-Agent": "QR-Snip-Website"})
            with urlopen(request, timeout=120) as response, tempfile.NamedTemporaryFile(
                dir=DOWNLOADS, delete=False
            ) as temp:
                temp_name = temp.name
                while chunk := response.read(1024 * 1024):
                    temp.write(chunk)
            if not Path(temp_name).stat().st_size:
                raise OSError("Downloaded file is empty")
            os.replace(temp_name, target)
        finally:
            if temp_name and os.path.exists(temp_name):
                os.unlink(temp_name)


def main():
    try:
        ensure_downloads()
    except (OSError, URLError) as error:
        raise SystemExit(f"Could not prepare downloads: {error}\nConnect to the internet and try again.")
    handler = partial(SimpleHTTPRequestHandler, directory=str(PUBLIC))
    with ThreadingHTTPServer(("127.0.0.1", 8927), handler) as server:
        print("QR Snip is serving at http://localhost:8927 (Ctrl+C to stop)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
