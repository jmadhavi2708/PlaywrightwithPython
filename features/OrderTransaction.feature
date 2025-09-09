Feature: OrderTransaction
      Tests related to Order Transaction

Scenario Outline: Verify Order success message
    Given place the item order with <username> and <password>
    And the user is on landing page
    When I login to portal with <username> and <password>
    And navigate to orders page
    And select the orderId
    Then order message is successfully displayed
    Examples:
    | username            | password      |
    |standard_user        | secret_sauce  |
