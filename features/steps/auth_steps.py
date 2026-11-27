from behave import given, when, then

@given('the user is on the SauceDemo login page')
def step_open_login(context):
    context.login_page.load()

@when('the user enters username "{username}" and password "{password}"')
def step_enter_credentials(context, username, password):
    # Support empty string test cases
    u = "" if username == '""' else username
    p = "" if password == '""' else password
    context.login_page.enter_username(u)
    context.login_page.enter_password(p)

@when('clicks the login button')
def step_click_login(context):
    context.login_page.click_login()

@then('the user should be redirected to the inventory page')
def step_verify_inventory_url(context):
    assert "/inventory.html" in context.inventory_page.get_current_url()

@then('the page title should display "{expected_title}"')
def step_verify_title(context, expected_title):
    assert context.inventory_page.get_header_title() == expected_title

@then('an error message should display containing "{expected_error}"')
def step_verify_error(context, expected_error):
    assert context.login_page.is_error_displayed(), "Error message was not displayed"
    assert expected_error in context.login_page.get_error_message()

@given('the user is logged in as "{username}" with password "{password}"')
def step_logged_in_user(context, username, password):
    context.login_page.load()
    context.login_page.login(username, password)
    assert "/inventory.html" in context.inventory_page.get_current_url()

@when('the user opens the menu and clicks logout')
def step_logout(context):
    context.inventory_page.logout()

@then('the user should be redirected back to the login page')
def step_verify_logged_out(context):
    assert context.login_page.login_button.is_visible()
