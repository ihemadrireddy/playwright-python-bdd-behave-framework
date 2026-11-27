@inventory
Feature: Product Inventory Catalog & Sorting
  As an authenticated shopper
  I want to browse and sort products
  So that I can easily find items to purchase

  Background:
    Given the user is logged in as "standard_user" with password "secret_sauce"

  @smoke
  Scenario: Product catalog displays expected count
    Then the product inventory should display 6 items

  @regression
  Scenario: Sort products by price from low to high
    When the user sorts products by "lohi"
    Then the products should be ordered by price ascending

  @regression
  Scenario: Sort products by price from high to low
    When the user sorts products by "hilo"
    Then the products should be ordered by price descending

  @regression
  Scenario: Sort products alphabetically Z to A
    When the user sorts products by "za"
    Then the products should be ordered by name descending
