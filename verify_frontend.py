
from playwright.sync_api import sync_playwright, expect
import time

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    # 1. Navigate to the page
    page.goto("http://localhost:8080/scroll.html")

    # 2. Check initial state (Scene 01)
    # Nutrients should be invisible (opacity 0 or not present/visible)
    # Scroll is at 0

    print("Checking Scene 1...")
    # Take screenshot of initial state
    page.screenshot(path="/home/jules/verification/scene_01.png")

    # 3. Scroll to Scene 02 (Boat)
    # Scroll down to trigger boat movement.
    # Page height is ~400vh.
    # Scene 2 is roughly 25% down.
    print("Scrolling to Scene 2 (Boat)...")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight * 0.25)")
    time.sleep(1) # wait for transition
    page.screenshot(path="/home/jules/verification/scene_02_boat.png")

    # Check for Fe circles
    fe_count = page.evaluate("document.querySelectorAll('.fe').length")
    print(f"Fe Count: {fe_count}")

    # 4. Scroll to Scene 03 (Zoom)
    # Zoom starts around 40-50%.
    print("Scrolling to Scene 3 (Zoom)...")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight * 0.50)")
    time.sleep(1)

    # Check zoom level visually via screenshot
    page.screenshot(path="/home/jules/verification/scene_03_zoom.png")

    # 5. Scroll to Scene 04 (Bloom)
    # Bloom starts around 60-70%+.
    print("Scrolling to Scene 4 (Bloom)...")
    page.evaluate("window.scrollTo(0, document.body.scrollHeight * 0.90)")
    time.sleep(1)
    page.screenshot(path="/home/jules/verification/scene_04_bloom.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
