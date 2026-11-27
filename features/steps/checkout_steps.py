from behave import when, then

@when('the user adds "{product_name}" to the cart')
def step_add_cart(context, product_name):
    context.inventory_page.add_product_to_cart(product_name)

@then('the cart badge count should be {expected_count:d}')
def step_verify_badge(context, expected_count):
    assert context.inventory_page.get_cart_badge_count() == expected_count

@when('navigates to the shopping cart')
def step_go_to_cart(context):
    context.inventory_page.go_to_cart()

@when('proceeds to the checkout step')
def step_proceed_checkout(context):
    context.cart_page.proceed_to_checkout()

@when('enters checkout information with first name "{first_name}", last name "{last_name}", and postal code "{postal_code}"')
def step_fill_info(context, first_name, last_name, postal_code):
    context.checkout_page.fill_customer_info(first_name, last_name, postal_code)

@when('completes the order purchase')
def step_complete_order(context):
    context.checkout_page.complete_order()

@then('the order confirmation message should display "{expected_message}"')
def step_verify_order_message(context, expected_message):
    assert expected_message in context.checkout_page.complete_header.inner_text()
