@testcase
Feature: Home Assignment
  @2.1testcase
  Scenario:Close warning message for game rated 18+
    Given I access the "restrictions_url"
    Then I can see the "age warning message" is displayed
    Then I click the "continue" button
    Then I can see the "game Action Taimanin" is displayed
    Then I click the "refresh" button
    Then I can not see the "age warning message"
  @3testcase
  Scenario: Validate an item in dropdown list
    Given I access the "store_onstove_url"
    Then I fill the text "lord" in the search box
    Then I can see the "Lord Nine" is in the search result
  @4testcase
  Scenario: Validate the total items in search result page
    Given I access the "store_onstove_url"
    Then I fill the text "play game" in the search box
    Then I press enter
    Then I click the "Base Game" button
    Then I click the "+19" button
    Then I verify the number of result

  @5testcase
  Scenario:Validate hover feature
    Given I access the "store_onstove_url"
    Then I fill the text "Love of" in the search box
    Then I press enter
    Then I click the Grid view button
    Then I hover on "Pulse of Love"
    Then I can see the "heart icon" is displayed
    Then I can see the "cart icon" is displayed
    Then I can see the "Pulse of Love" is displayed

