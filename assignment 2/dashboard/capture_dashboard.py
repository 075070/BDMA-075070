"""Capture a real browser screenshot of the running Streamlit dashboard."""
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path(__file__).resolve().parents[1] / "outputs" / "dashboard_screenshot.png"
out.parent.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1600, "height": 1100}, device_scale_factor=1)
    page.goto("http://127.0.0.1:8501", wait_until="networkidle", timeout=120000)
    page.get_by_text("Online Retail — Assignment 2 Dashboard").wait_for(timeout=60000)
    page.wait_for_timeout(4000)
    page.screenshot(path=str(out), full_page=True)
    browser.close()

print(f"Dashboard screenshot saved: {out}")
