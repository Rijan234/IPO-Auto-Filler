from playwright.sync_api import sync_playwright

from config import load_settings
from ipo import open_asba_ipo_list
from login import hold_session, login, logout


def run() -> None:
    settings = load_settings()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login(page, settings)
        open_asba_ipo_list(page)

        hold_session(page)
        logout(page)
        browser.close()


if __name__ == "__main__":
    run()
