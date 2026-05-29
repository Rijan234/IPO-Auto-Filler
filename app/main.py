from playwright.sync_api import sync_playwright

from config import load_settings
from ipo import open_asba_ipo_list
from login import login


def run() -> None:
    settings = load_settings()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login(page, settings)
        open_asba_ipo_list(page)

        input("On ASBA IPO list. Press Enter to close...")
        browser.close()


if __name__ == "__main__":
    run()
