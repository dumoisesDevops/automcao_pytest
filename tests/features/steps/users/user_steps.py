from behave import given, when, then
from src.clients.user_client import UserClient

@given("the API user client is ready")
def step_impl(context):
    context.client = UserClient()

@when("I request user 1")
def step_impl(context):
    context.response = context.client.get_user(1)

@then("the response status should be 200")
def step_impl(context):
    assert context.response.status_code == 200

@then("the user id should be 1")
def step_impl(context):
    assert context.response.json()["id"] == 1
