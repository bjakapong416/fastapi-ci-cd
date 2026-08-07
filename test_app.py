"""
Unit Tests for FastAPI Application
ทดสอบ endpoints ของ FastAPI
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Import your app
from main import app, Base, get_db, UserSchema, UserDB

# ============================================
# Setup Test Database
# ============================================

# ใช้ SQLite in-memory สำหรับ testing (เร็วและสะอาด)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create test tables
Base.metadata.create_all(bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

# Create test client
client = TestClient(app)


# ============================================
# Test Classes
# ============================================

class TestRootEndpoint:
    """ทดสอบ Root Endpoint"""

    def test_read_root(self):
        """ทดสอบ GET /"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.json() == {"message": "Hello from FastAPI!"}

    def test_root_response_type(self):
        """ทดสอบว่า response เป็น JSON"""
        response = client.get("/")
        assert response.headers["content-type"] == "application/json"


class TestHealthEndpoint:
    """ทดสอบ Health Check Endpoint"""

    def test_health_check_status_200(self):
        """ทดสอบ GET /health"""
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_check_response(self):
        """ทดสอบว่า health check return correct format"""
        response = client.get("/health")
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"


class TestCreateUser:
    """ทดสอบ Create User Endpoint"""

    def test_create_user_success(self):
        """ทดสอบสร้างผู้ใช้ใหม่"""
        user_data = {
            "name": "John Doe",
            "email": "john@example.com"
        }
        response = client.post("/users/", json=user_data)
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "John Doe"
        assert data["email"] == "john@example.com"
        assert "id" in data

    def test_create_user_duplicate_email(self):
        """ทดสอบ error เมื่อ email ซ้ำ"""
        user_data = {
            "name": "Jane Doe",
            "email": "jane@example.com"
        }
        # Create first user
        response1 = client.post("/users/", json=user_data)
        assert response1.status_code == 200

        # Try to create duplicate
        response2 = client.post("/users/", json=user_data)
        assert response2.status_code != 200  # Should fail

    def test_create_user_missing_name(self):
        """ทดสอบ error เมื่อ missing name"""
        user_data = {"email": "test@example.com"}
        response = client.post("/users/", json=user_data)
        assert response.status_code == 422  # Validation error

    def test_create_user_missing_email(self):
        """ทดสอบ error เมื่อ missing email"""
        user_data = {"name": "Test User"}
        response = client.post("/users/", json=user_data)
        assert response.status_code == 422  # Validation error


class TestGetUsers:
    """ทดสอบ Get Users Endpoint"""

    def test_get_users_empty(self):
        """ทดสอบ GET /users/ when empty"""
        response = client.get("/users/")
        assert response.status_code == 200
        assert response.json() == []

    def test_get_users_after_create(self):
        """ทดสอบ GET /users/ after creating users"""
        # Create a user
        user_data = {
            "name": "Test User",
            "email": "test123@example.com"
        }
        create_response = client.post("/users/", json=user_data)
        assert create_response.status_code == 200

        # Get users
        get_response = client.get("/users/")
        assert get_response.status_code == 200
        users = get_response.json()
        assert len(users) > 0
        assert users[0]["name"] == "Test User"

    def test_get_users_response_format(self):
        """ทดสอบ response format"""
        # Create a user first
        client.post("/users/", json={
            "name": "Format Test",
            "email": "format@example.com"
        })

        # Get users
        response = client.get("/users/")
        assert response.status_code == 200
        users = response.json()
        assert isinstance(users, list)
        if len(users) > 0:
            user = users[0]
            assert "id" in user
            assert "name" in user
            assert "email" in user


class TestErrorHandling:
    """ทดสอบ Error Handling"""

    def test_404_error(self):
        """ทดสอบ 404 Not Found"""
        response = client.get("/api/nonexistent")
        assert response.status_code == 404

    def test_invalid_method(self):
        """ทดสอบ invalid HTTP method"""
        response = client.delete("/users/")
        # Should be method not allowed or 404
        assert response.status_code in [404, 405]


class TestDatabase:
    """ทดสอบ Database Connection"""

    def test_database_connection(self):
        """ทดสอบว่า database เชื่อมต่อได้"""
        try:
            # Create a user to test database
            response = client.post("/users/", json={
                "name": "DB Test",
                "email": f"db-test-{__import__('time').time()}@example.com"
            })
            assert response.status_code == 200
            print("✅ Database connection successful")
        except Exception as e:
            pytest.fail(f"Database connection failed: {str(e)}")


# ============================================
# Fixtures
# ============================================

@pytest.fixture(autouse=True)
def clear_database():
    """Clear database before each test"""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    # Cleanup after test
    Base.metadata.drop_all(bind=engine)


# ============================================
# Run tests
# ============================================

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
