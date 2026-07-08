from playwright.sync_api import sync_playwright


class AmazonChecker:

    def check(self):

        with sync_playwright() as p:

            browser = p.chromium.launch(headless=True)

            page = browser.new_page()

            page.goto(
                "https://www.amazon.in/s?k=ps5",
                timeout=60000
            )

            print(page.title())

            browser.close()