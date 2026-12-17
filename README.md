# QR Snip website

A small, self-hosted website for QR Snip. Python 3.8 or newer is required; there are no packages to install.

On the Raspberry Pi:

```sh
git clone https://github.com/MrSpots1/qrsnip-website.git
cd qrsnip-website
python3 server.py
```

The first run downloads the three Windows executables from this repository's GitHub release into `public/downloads/`. Subsequent runs serve the saved files, even offline. The website and the downloads are served together at **http://localhost:8927**. Press Ctrl+C to stop it; keep the command running while the site is in use.

The server listens only on the Pi's loopback interface. To publish `https://qrsnip.taytanium.com`, point that hostname at your existing public endpoint and configure your reverse proxy or tunnel to forward it to `http://127.0.0.1:8927`, with HTTPS enabled. The command alone does not configure DNS, a reverse proxy, HTTPS, or automatic startup.

To update the distributed binaries, publish new release assets and update `RELEASE` in `server.py`; remove the old local files in `public/downloads/` so the new ones are fetched. The current binaries are cross-built on Linux; the QR Snip project recommends Windows-built distributions because cross-built apps may lack the application icon and open an extra console window.
