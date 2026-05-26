Part 2: Written Summary

 What I accomplished
- Automated 4 test scenarios for Stove store using Playwright + pytest-bdd
- Implemented Page Object Model pattern for maintainability
- Covered scenarios: age restriction warning, search dropdown, 
  pagination count validation, and hover feature
- I found a bug when searching game with text "action" combine "Base Game" combine"19+", there are actual 80 game items. However, xthe search result display : 81 items 
Time spent on Part 1: 7 hours


What I would improve with more time
- Fix selector stability (replace long CSS selectors with semantic locators)
- Add conftest.py for browser configuration (env.,headed/headless)
- Config to run test with the Deskstop app 
- Add reporting configuration

What constitutes a good approach to automation
-Select testcase properly 
-Maintainability
-Stability/reliability
-Fast execution
-Reusable framework
-CI/CD integration
-Reporting/logging
