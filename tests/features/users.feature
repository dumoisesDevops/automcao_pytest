Feature: Users API
  Scenario: Get a user successfully
    Given the API user client is ready
    When I request user 1
    Then the response status should be 200
    And the user id should be 1
