
from playwright.sync_api import expect, Locator, Page
from pages.store_onstove_page import storeOnstovePage
def assert_locator_visible(locator: Locator, message: str = ""):
    expect(locator).to_be_visible(timeout=5000)

def assert_locator_not_visible(locator: Locator, message: str = ""):
    expect(locator).not_to_be_visible(timeout=5000)





