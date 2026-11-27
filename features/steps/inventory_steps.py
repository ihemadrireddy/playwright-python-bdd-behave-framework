from behave import when, then

@then('the product inventory should display {count:d} items')
def step_verify_count(context, count):
    actual_count = context.inventory_page.get_items_count()
    assert actual_count == count, f"Expected {count} items, got {actual_count}"

@when('the user sorts products by "{sort_option}"')
def step_sort_products(context, sort_option):
    context.inventory_page.select_sort_option(sort_option)

@then('the products should be ordered by price ascending')
def step_verify_price_asc(context):
    prices = context.inventory_page.get_all_product_prices()
    assert prices == sorted(prices), f"Prices not ascending: {prices}"

@then('the products should be ordered by price descending')
def step_verify_price_desc(context):
    prices = context.inventory_page.get_all_product_prices()
    assert prices == sorted(prices, reverse=True), f"Prices not descending: {prices}"

@then('the products should be ordered by name descending')
def step_verify_name_desc(context):
    names = context.inventory_page.get_all_product_names()
    assert names == sorted(names, reverse=True), f"Names not descending: {names}"
