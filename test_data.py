import random
import time


class Endpoints:
    PETS = "/pets/"
    PETS_FIND_BY_STATUS = "/pets/findByStatus"
    STORE_ORDER = "/store/order"

    @staticmethod
    def pet(pet_id):
        return f"/pets/{pet_id}"

    @staticmethod
    def order(order_id):
        return f"/store/order/{order_id}"


PET_STATUSES = ["available", "sold", "pending"]


class PetFactory:
    """Generates unique pet payloads for test isolation."""

    _id_base = int(time.time()) % 100000 + 100000

    @classmethod
    def _next_id(cls):
        cls._id_base += 1
        return cls._id_base

    @classmethod
    def create(cls, status="available", pet_type="dog"):
        pet_id = cls._next_id()
        return {
            "id": pet_id,
            "name": f"testpet_{pet_id}",
            "type": pet_type,
            "status": status
        }

    @staticmethod
    def nonexistent_ids(count=3):
        """Generate IDs in a high range that never collide with created pets."""
        return [random.randint(900000, 999999) for _ in range(count)]


INVALID_PET_STATUSES = ["unknown", "deleted", ""]
EXPECTED_PET_NOT_FOUND_MSG = "not found"
EXPECTED_INVALID_STATUS_MSG = "Invalid pet status"

ORDER_PATCH_STATUSES = ["sold", "available"]
EXPECTED_ORDER_UPDATE_MSG = "Order and pet status updated successfully"
EXPECTED_ORDER_NOT_FOUND_MSG = "Order not found"
