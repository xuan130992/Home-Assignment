import pytest
from playwright.sync_api import Page
from allure_commons import fixture
from pytest_bdd import given, when, then, scenarios, parsers, scenario
from pages.store_onstove_page import storeOnstovePage
from helper.field_assertions import assert_locator_visible,assert_locator_not_visible
scenarios("../features/testcase.feature")
@pytest.fixture
def storeOnstove_page(page:Page):
    return storeOnstovePage(page)
@pytest.fixture
def assert_locator_visible_page(page:Page):
    return assert_locator_visible(page)
#==================steps=======================
@given(parsers.cfparse('I access the "{field}"'))
def access_restrictions_url(storeOnstove_page,field:str):
    storeOnstove_page.click_action(field)
@then(parsers.cfparse('I can see the "{field}" is displayed'))
def assert_field_visible(storeOnstove_page,field):
    locator= storeOnstove_page.get_locator(field)
    assert_locator_visible(locator)
@then(parsers.cfparse('I click the "{field}" button'))
def click_actions(storeOnstove_page,field):
    storeOnstove_page.click_action(field)
@then(parsers.cfparse('I can not see the "{field}"'))
def assert_field_not_visible(storeOnstove_page,field):
    locator= storeOnstove_page.get_locator(field)
    assert_locator_not_visible(locator)
@then(parsers.cfparse('I fill the text "{field}" in the search box'))
def fill(storeOnstove_page,field:str):
    storeOnstove_page.fill_search_action(field)
@then(parsers.cfparse('I can see the "{field}" is in the search result'))
def verify_search_result(storeOnstove_page,field):
    locator= storeOnstove_page.get_locator(field)
    assert_locator_visible(locator)
@then('I press enter')
def press_enter(page:Page):
    page.keyboard.press('Enter')
    page.wait_for_load_state(timeout=5000)

@then('I verify the number of result')
def verify_result(storeOnstove_page,page:Page):
    storeOnstove_page.assert_search_result_count(page)

@then('I hover on "Pulse of Love"')
def hover(storeOnstove_page,page:Page):
    storeOnstove_page.pulseOfLove_game.hover()


@then('I click the Grid view button')
def click_grid_view(storeOnstove_page,page:Page):
    # page.wait_for_timeout(5000)
    page.wait_for_load_state("networkidle")
    storeOnstove_page.gridView_btn.click()
    print("co run case nay")
    page.wait_for_load_state("networkidle", timeout=5000)
