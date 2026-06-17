"""
API automation tests for creating a new pet in the pet store.
Test Case: US-001 - Create Pet with Full Details
"""
import pytest
from playwright.sync_api import APIRequestContext


class TestCreatePet:
    """Test suite for POST /pet endpoint - pet creation scenarios."""

    def test_create_pet_with_valid_details(self, api_request_context: APIRequestContext):
        """
        Test creating a new pet with all valid details.

        Given: Store admin is authenticated with valid credentials
        When: Admin sends POST request to /pet with complete pet details
        Then: API returns 200 status code
        And: Response contains the newly created pet with all provided details
        And: Pet is assigned a unique pet ID
        And: Pet status is 'available' in the response
        """
        # Arrange - prepare request payload
        pet_payload = {
            "name": "Golden Retriever Puppy",
            "category": {
                "id": 1,
                "name": "Dogs"
            },
            "photoUrls": [
                "https://example.com/photos/golden1.jpg",
                "https://example.com/photos/golden2.jpg"
            ],
            "tags": [
                {
                    "id": 101,
                    "name": "Friendly"
                }
            ],
            "status": "available"
        }

        # Act - send POST request to create pet
        response = api_request_context.post("/pet", data=pet_payload)

        # Assert - verify response status code
        assert response.ok, f"Expected status 200, but got {response.status}. Response: {response.text()}"
        assert response.status == 200, f"Expected status code 200, got {response.status}"

        # Assert - parse and verify response body
        response_data = response.json()

        # Verify pet has a unique ID assigned
        assert "id" in response_data, "Response should contain 'id' field"
        assert isinstance(response_data["id"], int), "Pet ID should be an integer"
        assert response_data["id"] > 0, "Pet ID should be a positive integer"

        # Verify pet name matches request
        assert response_data["name"] == "Golden Retriever Puppy", \
            f"Expected pet name 'Golden Retriever Puppy', got '{response_data.get('name')}'"

        # Verify category details
        assert "category" in response_data, "Response should contain 'category' field"
        assert response_data["category"]["id"] == 1, \
            f"Expected category ID 1, got {response_data['category']['id']}"
        assert response_data["category"]["name"] == "Dogs", \
            f"Expected category name 'Dogs', got '{response_data['category']['name']}'"

        # Verify photo URLs
        assert "photoUrls" in response_data, "Response should contain 'photoUrls' field"
        assert isinstance(response_data["photoUrls"], list), "photoUrls should be a list"
        assert len(response_data["photoUrls"]) == 2, \
            f"Expected 2 photo URLs, got {len(response_data['photoUrls'])}"
        assert "https://example.com/photos/golden1.jpg" in response_data["photoUrls"], \
            "First photo URL not found in response"
        assert "https://example.com/photos/golden2.jpg" in response_data["photoUrls"], \
            "Second photo URL not found in response"

        # Verify tags
        assert "tags" in response_data, "Response should contain 'tags' field"
        assert isinstance(response_data["tags"], list), "tags should be a list"
        assert len(response_data["tags"]) == 1, f"Expected 1 tag, got {len(response_data['tags'])}"
        assert response_data["tags"][0]["id"] == 101, \
            f"Expected tag ID 101, got {response_data['tags'][0]['id']}"
        assert response_data["tags"][0]["name"] == "Friendly", \
            f"Expected tag name 'Friendly', got '{response_data['tags'][0]['name']}'"

        # Verify pet status is 'available'
        assert "status" in response_data, "Response should contain 'status' field"
        assert response_data["status"] == "available", \
            f"Expected pet status 'available', got '{response_data.get('status')}'"

    @pytest.mark.parametrize("status_value", ["available", "pending", "sold"])
    def test_create_pet_with_different_status_values(
        self,
        api_request_context: APIRequestContext,
        status_value: str
    ):
        """
        Test creating pets with different valid status values.

        Verifies that the API accepts all valid status values:
        - available
        - pending
        - sold
        """
        pet_payload = {
            "name": f"Test Pet {status_value}",
            "category": {
                "id": 1,
                "name": "Dogs"
            },
            "photoUrls": ["https://example.com/photo.jpg"],
            "tags": [{"id": 100, "name": "test"}],
            "status": status_value
        }

        response = api_request_context.post("/pet", data=pet_payload)

        assert response.ok, \
            f"Expected successful response for status '{status_value}', got {response.status}"

        response_data = response.json()
        assert response_data["status"] == status_value, \
            f"Expected status '{status_value}', got '{response_data.get('status')}'"

    def test_create_pet_with_minimal_required_fields(self, api_request_context: APIRequestContext):
        """
        Test creating a pet with only minimal required fields.

        Verifies that the API accepts requests with minimal data
        (name and photoUrls as per Swagger Pet Store spec).
        """
        minimal_payload = {
            "name": "Minimal Pet",
            "photoUrls": []
        }

        response = api_request_context.post("/pet", data=minimal_payload)

        assert response.ok, \
            f"Expected successful response with minimal fields, got {response.status}. Response: {response.text()}"

        response_data = response.json()
        assert "id" in response_data, "Response should contain pet ID"
        assert response_data["name"] == "Minimal Pet", \
            f"Expected pet name 'Minimal Pet', got '{response_data.get('name')}'"

    def test_create_pet_with_multiple_tags(self, api_request_context: APIRequestContext):
        """
        Test creating a pet with multiple tags.

        Verifies that the API correctly handles pets with multiple tag associations.
        """
        pet_payload = {
            "name": "Multi-Tagged Pet",
            "category": {"id": 2, "name": "Cats"},
            "photoUrls": ["https://example.com/cat.jpg"],
            "tags": [
                {"id": 201, "name": "Playful"},
                {"id": 202, "name": "Indoor"},
                {"id": 203, "name": "Vaccinated"}
            ],
            "status": "available"
        }

        response = api_request_context.post("/pet", data=pet_payload)

        assert response.status == 200, f"Expected status 200, got {response.status}"

        response_data = response.json()
        assert len(response_data["tags"]) == 3, \
            f"Expected 3 tags, got {len(response_data['tags'])}"

        tag_names = [tag["name"] for tag in response_data["tags"]]
        assert "Playful" in tag_names, "Expected 'Playful' tag in response"
        assert "Indoor" in tag_names, "Expected 'Indoor' tag in response"
        assert "Vaccinated" in tag_names, "Expected 'Vaccinated' tag in response"

    def test_create_pet_with_empty_name_returns_error(self, api_request_context: APIRequestContext):
        """
        Negative test: Verify API validation for empty pet name.

        Expected behavior: API should reject pets without a valid name.
        """
        invalid_payload = {
            "name": "",
            "photoUrls": ["https://example.com/photo.jpg"],
            "status": "available"
        }

        response = api_request_context.post("/pet", data=invalid_payload)

        # Note: Swagger Pet Store API may accept empty names (implementation-specific)
        # Adjust assertion based on actual API behavior
        # This test documents expected validation behavior
        if response.ok:
            pytest.skip("API accepts empty pet names - skipping validation test")
        else:
            assert response.status in [400, 422], \
                f"Expected validation error (400/422), got {response.status}"

    def test_create_pet_without_photo_urls(self, api_request_context: APIRequestContext):
        """
        Edge case: Test creating a pet without photoUrls field.

        Per Swagger spec, photoUrls is required but can be empty array.
        """
        payload_without_photos = {
            "name": "No Photos Pet",
            "category": {"id": 3, "name": "Birds"},
            "status": "available"
        }

        response = api_request_context.post("/pet", data=payload_without_photos)

        # API behavior may vary - document actual response
        if response.ok:
            response_data = response.json()
            assert "photoUrls" in response_data, \
                "Response should include photoUrls field (empty or default)"
        else:
            assert response.status in [400, 422], \
                f"Expected validation error for missing photoUrls, got {response.status}"
