import logging
import pytest
import api_helpers
import schemas
from jsonschema import validate
from test_data import Endpoints, PetFactory

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)


@pytest.fixture(autouse=True)
def log_test_info(request):
    logging.info("Starting: %s", request.node.name)
    yield
    logging.info("Finished: %s", request.node.name)


@pytest.fixture
def create_pet():
    """Create a unique pet and return its data for test isolation."""
    pet_data = PetFactory.create()
    logger.info("Creating pet with id=%d", pet_data["id"])
    response = api_helpers.post_api_data(Endpoints.PETS, pet_data)
    assert response.status_code == 201
    validate(instance=response.json(), schema=schemas.pet)
    yield pet_data
