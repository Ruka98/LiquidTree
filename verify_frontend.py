
import os
from playwright.sync_api import sync_playwright

def verify_scenes(page):
    # Get window height
    viewport_height = page.viewport_size['height']

    def scroll_to_progress(p):
        page.evaluate(f"""
            const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
            window.scrollTo(0, maxScroll * {p});
            window.dispatchEvent(new Event('scroll'));
        """)
        # Wait for transition
        page.wait_for_timeout(500)

    # 1. Scene 1 (0.10) - Should be clean
    scroll_to_progress(0.10)
    page.screenshot(path="verification/scene1_clean.png")
    print("Captured Scene 1")

    # 2. Absorb (0.56) - Nutrients visible, zoomed in
    scroll_to_progress(0.56)
    page.screenshot(path="verification/scene3_absorb.png")
    print("Captured Absorb")

    # 3. Gap (0.64) - Nutrients gone, O2 not yet started
    scroll_to_progress(0.64)
    page.screenshot(path="verification/scene3_gap.png")
    print("Captured Gap")

    # 4. Grow/O2 (0.75) - Diatoms big, O2 visible
    scroll_to_progress(0.75)
    page.screenshot(path="verification/scene3_grow_o2.png")
    print("Captured Grow/O2")

    # 5. Bloom (0.90) - Zoomed out, bloom visible
    scroll_to_progress(0.90)
    page.screenshot(path="verification/scene4_bloom.png")
    print("Captured Bloom")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={'width': 1200, 'height': 800})

        # Load local file
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/scroll.html")

        verify_scenes(page)
        browser.close()
