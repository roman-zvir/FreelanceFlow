# -*- coding: utf-8 -*-
"""Скріншоти FreelanceFlow для презентації (1920×1080 viewport, @2x)."""
import hashlib
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).parent
APP = ROOT / "freelanceflow"
OUT = ROOT / "presentation_assets"
OUT.mkdir(exist_ok=True)

BASE = "http://localhost:3000"
EMAIL = "demo@freelanceflow.local"
PASSWORD = "demo123"

VIEWPORT = {"width": 1920, "height": 1080}
SCALE = 2

SHOTS = (
    "01_login.png",
    "02_constellation.png",
    "03_kanban.png",
    "04_invoices.png",
    "05_settings.png",
)


def ensure_db():
    subprocess.run(
        ["npm", "run", "db:seed"],
        cwd=APP,
        shell=True,
        check=False,
        capture_output=True,
    )


def start_server():
    proc = subprocess.Popen(
        ["npm", "run", "dev", "--", "-p", "3000"],
        cwd=APP,
        shell=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(90):
        try:
            import urllib.request

            urllib.request.urlopen(BASE, timeout=2)
            return proc
        except Exception:
            time.sleep(1)
    proc.kill()
    raise RuntimeError("Dev server did not start on :3000")


def hide_cursor(page):
    page.add_style_tag(content="*, *::before, *::after { cursor: none !important; }")
    page.mouse.move(0, 0)


def wait_main(page, timeout=30000):
    page.wait_for_selector("main", timeout=timeout)
    page.wait_for_load_state("networkidle")
    hide_cursor(page)
    page.wait_for_timeout(600)


def capture_login(browser):
    """01: /login ДО submit — окремий контекст без cookies."""
    ctx = browser.new_context(viewport=VIEWPORT, device_scale_factor=SCALE)
    page = ctx.new_page()
    page.goto(f"{BASE}/login", wait_until="networkidle", timeout=90000)
    page.wait_for_selector('input[type="email"]', timeout=30000)
    page.wait_for_selector('button[type="submit"]', timeout=30000)
    hide_cursor(page)
    page.wait_for_timeout(900)
    page.locator("main").screenshot(path=str(OUT / "01_login.png"))
    ctx.close()


def capture_authenticated(browser):
    ctx = browser.new_context(viewport=VIEWPORT, device_scale_factor=SCALE)
    page = ctx.new_page()

    page.goto(f"{BASE}/login", wait_until="networkidle", timeout=90000)
    page.wait_for_selector('input[type="email"]', timeout=30000)
    page.fill('input[type="email"]', EMAIL)
    page.fill('input[type="password"]', PASSWORD)
    hide_cursor(page)
    page.click('button[type="submit"]')
    page.wait_for_url("**/dashboard**", timeout=45000)
    page.wait_for_timeout(1500)

    page.goto(f"{BASE}/dashboard", wait_until="networkidle", timeout=60000)
    wait_main(page)
    page.wait_for_timeout(1200)
    page.locator("main").screenshot(path=str(OUT / "02_constellation.png"))

    client_link = page.locator('a[href*="/dashboard/clients/"]').first
    client_link.wait_for(state="visible", timeout=20000)
    client_link.click()
    page.wait_for_url("**/dashboard/clients/**", timeout=30000)
    wait_main(page)
    page.wait_for_timeout(1200)
    page.locator("main").screenshot(path=str(OUT / "03_kanban.png"))

    page.goto(f"{BASE}/dashboard/invoices", wait_until="networkidle", timeout=60000)
    wait_main(page)
    page.wait_for_timeout(1000)
    page.locator("main").screenshot(path=str(OUT / "04_invoices.png"))

    page.goto(f"{BASE}/dashboard/settings", wait_until="networkidle", timeout=60000)
    wait_main(page)
    page.wait_for_timeout(1000)
    page.locator("main").screenshot(path=str(OUT / "05_settings.png"))

    ctx.close()


def verify_unique():
    hashes: dict[str, str] = {}
    for name in SHOTS:
        p = OUT / name
        if not p.exists():
            print(f"  MISSING: {name}")
            continue
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if h in hashes.values():
            print(f"  WARN: {name} duplicate of another screenshot")
        hashes[name] = h
        print(f"  {name}: {p.stat().st_size // 1024} KB  md5={h[:8]}")


def capture():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        capture_login(browser)
        capture_authenticated(browser)
        browser.close()

    print("Screenshots saved to presentation_assets/")
    verify_unique()


def main():
    ensure_db()
    server = None
    try:
        server = start_server()
        capture()
    finally:
        if server:
            server.terminate()
            try:
                server.wait(timeout=8)
            except Exception:
                server.kill()


if __name__ == "__main__":
    main()
