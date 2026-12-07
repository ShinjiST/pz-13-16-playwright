import os
from playwright.sync_api import sync_playwright, expect


def _launch_browser(p):
    if os.getenv("CI"):
        return p.chromium.launch(headless=True)
    return p.chromium.launch(headless=True, channel="msedge")


def test_open_product_page():
    with sync_playwright() as p:
        browser = _launch_browser(p)
        page = browser.new_page()
        page.goto("https://academybugs.com/find-bugs/", timeout=60000)

        page.get_by_role("link", name="DNK Yellow Shoes").first.click()
        expect(page.locator("h1").first).to_contain_text("DNK Yellow Shoes")
        expect(page.locator("body")).to_contain_text("$45.00")

        browser.close()


def test_add_to_cart():
    with sync_playwright() as p:
        browser = _launch_browser(p)
        page = browser.new_page()
        page.goto("https://academybugs.com/store/dnk-yellow-shoes/", timeout=60000)

        page.get_by_role("button", name="ADD TO CART").click()
        expect(page).to_have_url(
            "https://academybugs.com/my-cart/", timeout=15000
        )
        expect(page.locator("body")).to_contain_text("DNK Yellow Shoes")

        browser.close()