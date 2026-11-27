@checkout
Feature: End-to-End Shopping & Checkout Workflow
  As a shopper
  I want to add items to my shopping cart and complete checkout
  So that I can receive my ordered items

  Background:
    Given the user is logged in as "standard_user" with password "secret_sauce"

  @smoke
  Scenario: Add items and check cart counter
    When the user adds "Sauce Labs Backpack" to the cart
    Then the cart badge count should be 1
    When the user adds "Sauce Labs Bike Light" to the cart
    Then the cart badge count should be 2

  @smoke @regression
  Scenario: Complete end-to-end checkout successfully
    When the user adds "Sauce Labs Backpack" to the cart
    And navigates to the shopping cart
    And proceeds to the checkout step
    And enters checkout information with first name "Hemadri", last name "Reddy", and postal code "560100"
    And completes the order purchase
    Then the order confirmation message should display "Thank you for your order!"
