from playwright.sync_api import sync_playwright, expect


def test_calculator_addition():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://127.0.0.1:8000")
        page.fill("#a", "2")
        page.fill("#b", "3")
        page.click("text=Add")

        result = page.locator("#result")
        expect(result).to_have_text("Result: 5")

        browser.close()