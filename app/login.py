import re
import time

from playwright.sync_api import Locator, Page

from config import SESSION_HOLD_SECONDS, Settings, URLs


def fill_angular_input(locator: Locator, value: str) -> None:
    locator.click()
    locator.fill(value)
    locator.dispatch_event("input")
    locator.dispatch_event("change")
    locator.blur()


def select_depository_participant(page: Page, dp_identifier: str) -> None:
    dp = dp_identifier.strip()
    page.wait_for_selector("#selectBranch select option", state="attached", timeout=30_000)

    page.locator("#selectBranch .select2-selection").click()
    page.wait_for_selector(".select2-container--open", state="visible")

    search = page.locator(".select2-container--open .select2-search__field")
    if search.count():
        search.fill(dp)

    if re.fullmatch(r"\d+", dp):
        option = page.locator(".select2-results__option").filter(
            has_text=re.compile(rf"\({re.escape(dp)}\)")
        )
    else:
        option = page.locator(".select2-results__option").filter(
            has_text=re.compile(re.escape(dp), re.I)
        )

    if option.count() == 0:
        raise SystemExit(f"No DP option found matching {dp!r}")

    option.first.click()
    rendered = page.locator("#selectBranch .select2-selection__rendered")
    rendered.wait_for(state="visible", timeout=10_000)
    if "Select your DP" in (rendered.inner_text() or ""):
        raise SystemExit(f"DP selection did not apply for {dp!r}")


def wait_for_dashboard(page: Page) -> None:
    page.wait_for_url(re.compile(r".*/#/dashboard"), timeout=60_000)
    page.wait_for_load_state("networkidle")


def login(page: Page, settings: Settings, urls: URLs = URLs()) -> None:
    page.goto(urls.login)
    page.wait_for_selector("#username", state="visible")

    select_depository_participant(page, settings.dp_id)
    fill_angular_input(page.locator("#username"), settings.username)
    fill_angular_input(page.locator("#password"), settings.password)

    login_btn = page.locator("button.sign-in[type='submit']")
    login_btn.wait_for(state="visible")
    page.wait_for_function(
        "() => !document.querySelector('button.sign-in[type=submit]')?.disabled",
        timeout=15_000,
    )
    login_btn.click()
    wait_for_dashboard(page)


def hold_session(page: Page, seconds: int = SESSION_HOLD_SECONDS) -> None:
    minutes = seconds // 60
    print(f"Session open for {minutes} minute(s). Browser stays open until logout...")
    time.sleep(seconds)


def logout(page: Page, urls: URLs = URLs()) -> None:
    logout_btn = page.locator("a, button").filter(has_text=re.compile(r"logout", re.I))
    if logout_btn.count():
        logout_btn.first.click()
        page.wait_for_url(re.compile(r".*/#/login"), timeout=30_000)
        return

    page.context.clear_cookies()
    page.goto(urls.login)
    page.wait_for_selector("#username", state="visible", timeout=30_000)
    print("Logged out.")
