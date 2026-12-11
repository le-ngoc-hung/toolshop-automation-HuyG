"""API coverage for Toolshop using Playwright APIRequestContext."""

import json
from pathlib import Path

import pytest

from conftest import new_email, register_user, strong_password


KEYWORDS = json.loads(
    (Path(__file__).parents[2] / "data" / "search_keywords.json").read_text(encoding="utf-8")
)


@pytest.mark.api
@pytest.mark.smoke
def test_status_returns_toolshop(api):
    """Goal: verify API availability. Precondition: API is reachable. Expected: Toolshop status."""
    response = api.get("/status")
    assert response.status == 200, response.text()
    assert response.json().get("app_name") == "Toolshop", response.text()


@pytest.mark.api
@pytest.mark.parametrize("case", KEYWORDS, ids=[item["keyword"] for item in KEYWORDS])
def test_product_search_is_data_driven(api, case):
    """Goal: verify product search filtering. Precondition: a keyword case comes from JSON. Expected: every result contains the keyword."""
    response = api.get("/products/search", params={"q": case["keyword"]})
    assert response.status == 200, response.text()
    body = response.json()
    assert isinstance(body.get("data"), list), response.text()
    assert body["data"], f"no results for {case['keyword']}: {response.text()}"
    assert all(case["must_contain"] in item["name"].lower() for item in body["data"]), response.text()


@pytest.mark.api
def test_products_response_has_pagination_and_product_shape(api):
    """Goal: verify GET /products JSON contract. Precondition: the API is reachable. Expected: valid pagination and product fields."""
    response = api.get("/products", params={"page": 1})
    assert response.status == 200, response.text()
    body = response.json()
    for key in ("current_page", "data", "per_page", "total", "last_page"):
        assert key in body, f"missing key {key}: {response.text()}"
    assert isinstance(body["data"], list)
    assert 0 < len(body["data"]) <= body["per_page"], response.text()
    for product in body["data"]:
        assert isinstance(product.get("id"), (str, int)), response.text()
        assert isinstance(product.get("name"), str) and product["name"].strip(), response.text()
        assert isinstance(product.get("price"), (int, float)) and product["price"] > 0, response.text()


@pytest.mark.api
@pytest.mark.parametrize(
    ("path", "expected_status"),
    [("/users/me", 401), ("/products/does-not-exist", 404)],
    ids=["protected-profile", "missing-product"],
)
def test_invalid_or_protected_resource_returns_4xx(api, path, expected_status):
    """Goal: verify error contracts. Precondition: the request targets a protected or missing resource. Expected: the documented 4xx status is returned."""
    response = api.get(path)
    assert response.status == expected_status, response.text()


@pytest.mark.api
def test_register_empty_body_returns_validation_errors(api):
    """Goal: verify required-field validation. Precondition: no registration fields are supplied. Expected: 422 with email and password errors."""
    response = api.post("/users/register", data={})
    assert response.status == 422, response.text()
    errors = response.json().get("errors", response.json())
    assert "email" in errors, response.text()
    assert "password" in errors, response.text()


@pytest.mark.api
def test_register_response_does_not_expose_password(api):
    """Goal: verify registration response privacy. Precondition: a unique valid test user is submitted. Expected: success without password field."""
    response = register_user(api, new_email(), strong_password())
    assert response.status == 201, f"registration returned HTTP {response.status}"
    has_password_field = "password" in response.json()
    assert not has_password_field, "registration response unexpectedly contains a password field"


@pytest.mark.api
def test_users_me_with_bearer_token_returns_own_profile(api, auth_headers, test_user):
    """Goal: verify bearer authentication. Precondition: a unique test user has a valid bearer token. Expected: profile email matches the created user."""
    response = api.get("/users/me", headers=auth_headers)
    assert response.status == 200, f"profile request returned HTTP {response.status}"
    assert response.json().get("email") == test_user["email"], "profile email does not match the test user"


@pytest.mark.api
def test_cart_add_product_preserves_quantity(api, new_cart):
    """Goal: verify cart quantity persistence. Precondition: a new cart and a product are available. Expected: one item with quantity two."""
    products_response = api.get("/products", params={"page": 1})
    assert products_response.status == 200, products_response.text()
    product_id = products_response.json()["data"][0]["id"]

    add_response = api.post(
        f"/carts/{new_cart}",
        data={"product_id": product_id, "quantity": 2},
    )
    assert add_response.status in (200, 201), add_response.text()

    cart_response = api.get(f"/carts/{new_cart}")
    assert cart_response.status == 200, cart_response.text()
    cart = cart_response.json()
    items = cart.get("cart_items", cart.get("items", cart.get("products", [])))
    assert len(items) == 1, cart_response.text()
    assert items[0].get("product_id", items[0].get("id")) == product_id, cart_response.text()
    assert items[0]["quantity"] == 2, cart_response.text()
