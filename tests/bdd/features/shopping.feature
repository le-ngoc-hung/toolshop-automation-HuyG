Feature: Shopping cart totals
  A shopper searches for a tool and adds a chosen quantity to a fresh cart.
  The line amount and total must equal the displayed unit price times quantity.

  Scenario Outline: Search and add a product computes correct cart amounts
    Given a fresh shopper is on the catalogue
    When the shopper searches for "<keyword>"
    And opens the product "<product>"
    And adds quantity <quantity> to the cart
    And opens the cart
    Then the cart contains "<product>" with quantity <quantity>
    And the line amount equals the unit price times <quantity>
    And the cart total equals the expected line amount

    Examples:
      | keyword | product            | quantity |
      | pliers  | Combination Pliers | 1        |
      | hammer  | Claw Hammer        | 3        |
