"""
Integration tests for API endpoints.
"""


class TestChatAPI:
    """Test cases for chat API endpoints."""

    def test_create_chat(self, client):
        """Test creating a chat via API."""
        response = client.post("/api/v1/chats/", json={"title": "Test Chat"})

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Chat"
        assert "id" in data
        assert "created_at" in data

    def test_create_chat_empty_title(self, client):
        """Test creating a chat with empty title via API."""
        response = client.post("/api/v1/chats/", json={"title": ""})

        assert response.status_code == 422

    def test_get_chats(self, client):
        """Test getting all chats via API."""
        # Create a chat first
        client.post("/api/v1/chats/", json={"title": "Test Chat"})

        response = client.get("/api/v1/chats/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_get_chat_with_messages(self, client):
        """Test getting a chat with messages via API."""
        # Create a chat
        create_response = client.post("/api/v1/chats/", json={"title": "Test Chat"})
        chat_id = create_response.json()["id"]

        # Create a message
        client.post(f"/api/v1/chats/{chat_id}/messages/", json={"text": "Test Message"})

        response = client.get(f"/api/v1/chats/{chat_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == chat_id
        assert data["title"] == "Test Chat"
        assert "messages" in data
        assert len(data["messages"]) == 1

    def test_get_chat_not_found(self, client):
        """Test getting a non-existent chat via API."""
        response = client.get("/api/v1/chats/999")

        assert response.status_code == 404

    def test_update_chat(self, client):
        """Test updating a chat via API."""
        # Create a chat
        create_response = client.post("/api/v1/chats/", json={"title": "Test Chat"})
        chat_id = create_response.json()["id"]

        # Update the chat
        response = client.put(
            f"/api/v1/chats/{chat_id}", json={"title": "Updated Chat"}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Chat"
        assert data["id"] == chat_id

    def test_delete_chat(self, client):
        """Test deleting a chat via API."""
        # Create a chat
        create_response = client.post("/api/v1/chats/", json={"title": "Test Chat"})
        chat_id = create_response.json()["id"]

        # Delete the chat
        response = client.delete(f"/api/v1/chats/{chat_id}")

        assert response.status_code == 204

        # Verify chat is deleted
        get_response = client.get(f"/api/v1/chats/{chat_id}")
        assert get_response.status_code == 404

    def test_create_message(self, client):
        """Test creating a message via API."""
        # Create a chat
        create_response = client.post("/api/v1/chats/", json={"title": "Test Chat"})
        chat_id = create_response.json()["id"]

        # Create a message
        response = client.post(
            f"/api/v1/chats/{chat_id}/messages/", json={"text": "Test Message"}
        )

        assert response.status_code == 201
        data = response.json()
        assert data["text"] == "Test Message"
        assert data["chat_id"] == chat_id

    def test_create_message_chat_not_found(self, client):
        """Test creating a message for non-existent chat via API."""
        response = client.post(
            "/api/v1/chats/999/messages/", json={"text": "Test Message"}
        )

        assert response.status_code == 404

    def test_get_messages(self, client):
        """Test getting chat messages via API."""
        # Create a chat
        create_response = client.post("/api/v1/chats/", json={"title": "Test Chat"})
        chat_id = create_response.json()["id"]

        # Create messages
        for i in range(3):
            client.post(
                f"/api/v1/chats/{chat_id}/messages/", json={"text": f"Message {i}"}
            )

        response = client.get(f"/api/v1/chats/{chat_id}/messages/")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 3
