@auth
Feature: User Authentication & Security
  As a registered user
  I want to securely sign in to SauceDemo
  So that I can access my inventory and products

  @smoke
  Scenario: Successful login with valid credentials
    Given the user is on the SauceDemo login page
    When the user enters username "standard_user" and password "secret_sauce"
    And clicks the login button
    Then the user should be redirected to the inventory page
    And the page title should display "Products"

  @regression
  Scenario: Locked out user cannot log in
    Given the user is on the SauceDemo login page
    When the user enters username "locked_out_user" and password "secret_sauce"
    And clicks the login button
    Then an error message should display containing "Sorry, this user has been locked out"

  @regression
  Scenario Outline: Validation error on invalid login attempts
    Given the user is on the SauceDemo login page
    When the user enters username "<username>" and password "<password>"
    And clicks the login button
    Then an error message should display containing "<expected_error>"

    Examples:
      | username        | password          | expected_error                                                        |
      | standard_user   | wrong_password    | Username and password do not match any user in this service           |
      |                 | secret_sauce      | Username is required                                                  |
      | standard_user   |                   | Password is required                                                  |

  @smoke
  Scenario: Successful user logout
    Given the user is logged in as "standard_user" with password "secret_sauce"
    When the user opens the menu and clicks logout
    Then the user should be redirected back to the login page
