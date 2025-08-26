from jsonschema import validate
import pytest
import schemas
import api_helpers
import uuid
from hamcrest import assert_that, contains_string, is_


def _make_unique_pet_payload():
    pet_id = uuid.uuid4().int % 1_000_000
    return {
        "id": pet_id,
        "name": f"pet-{pet_id}",
        "type": "dog",         
        "status": "available"
    }

def _create_pet_and_get_id():
    pet_payload = _make_unique_pet_payload()
    resp = api_helpers.post_api_data("/pets/", pet_payload)
    assert resp.status_code == 201, f"Pet create failed: {resp.status_code} {resp.text}"
    return pet_payload["id"]

def _place_order_for_pet(pet_id):
    order_payload = {"pet_id": pet_id}
    resp = api_helpers.post_api_data("/store/order", order_payload)
    assert resp.status_code == 201,f"Order create failed: {resp.status_code} {resp.text}"
    return resp.json()["id"]
'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''
def test_patch_order_by_id():
    pet_id = _create_pet_and_get_id()
    order_id =_place_order_for_pet(pet_id)

    patch_payload = {"status": "sold"}
    resp = api_helpers.patch_api_data(f"/store/order/{order_id}",patch_payload)

    assert resp.status_code == 200
    assert resp.json().get("message") == "Order and pet status updated successfully"

def test_patch_order_by_id_invalid_status_400():
    pet_id = _create_pet_and_get_id()
    order_id = _place_order_for_pet(pet_id)

    resp = api_helpers.patch_api_data(f"/store/order/{order_id}",{"status": "not-a-real-status"})
    assert resp.status_code == 400

def test_patch_order_by_id_not_found_404():
    resp = api_helpers.patch_api_data("/store/order/does-not-exist",{"status": "sold"})
    assert resp.status_code == 404
    pass
