from fastapi.routing import APIRoute
from pydantic import ValidationError

from main import Item, app, health, read_item, read_root, update_item

ROUTES = {
    (route.path, tuple(sorted(route.methods or ())))
    for route in app.routes
    if isinstance(route, APIRoute)
}


def test_read_root():
    assert read_root() == {"Hello": "World"}


def test_read_item():
    assert read_item(5, q="search") == {"item_id": 5, "q": "search"}


def test_read_item_without_query():
    assert read_item(5) == {"item_id": 5, "q": None}


def test_update_item():
    item = Item(name="Widget", price=9.99)
    assert item.is_offer is None
    assert update_item(3, item) == {"item_name": "Widget", "item_id": 3}


def test_update_item_rejects_invalid_body():
    try:
        Item.model_validate({"name": "Widget"})
    except ValidationError:
        pass
    else:
        raise AssertionError("Item should require price")


def test_item_accepts_offer_flag():
    assert Item(name="Widget", price=9.99, is_offer=True).is_offer is True


def test_health():
    assert health() == {"status": "ok"}


def test_routes_are_registered():
    assert ("/", ("GET",)) in ROUTES
    assert ("/items/{item_id}", ("GET",)) in ROUTES
    assert ("/items/{item_id}", ("PUT",)) in ROUTES
    assert ("/health", ("GET",)) in ROUTES
