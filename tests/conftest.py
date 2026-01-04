import pytest
import sys
from pathlib import Path

# Add src directory to path
src_path = Path(__file__).parent.parent / 'src'
sys.path.insert(0, str(src_path))

from api_client import APIClient


@pytest.fixture
def api_client():
    """Fixture to provide an API client instance"""
    return APIClient()


@pytest.fixture
def sample_user_data():
    """Fixture providing sample user data for tests"""
    return {
        'name': 'Test User',
        'email': 'test@example.com',
        'username': 'testuser'
    }
