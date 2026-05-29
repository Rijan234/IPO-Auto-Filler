from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        page.goto(
            "https://meroshare.cdsc.com.np/#/login"
        )

        page.wait_for_timeout(10000)

        browser.close()


if __name__ == "__main__":
    main()