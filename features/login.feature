Feature: Login feature

Scenario: Valid login
  Given user is on login page
  When user enters email "supriyasr411@gmail.com" and password "123456"
  And clicks login button
  Then user should see dashboard