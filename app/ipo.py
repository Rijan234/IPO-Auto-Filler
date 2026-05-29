import re

from playwright.sync_api import Page

from config import URLs


def open_asba_ipo_list(page: Page, urls: URLs = URLs()) -> None:
    page.goto(urls.asba)
    page.wait_for_url(re.compile(r".*/#/asba"), timeout=30_000)
    page.wait_for_load_state("networkidle")
    page.wait_for_selector("table, mat-table, .mat-table", timeout=30_000)
