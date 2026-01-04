import requests
import os
from dotenv import load_dotenv

load_dotenv()


class APIClient:
    """Base API client for making HTTP requests"""

    def __init__(self, base_url=None, timeout=None):
        self.base_url = base_url or os.getenv('API_BASE_URL')
        self.timeout = timeout or int(os.getenv('TIMEOUT', 30))
        self.session = requests.Session()

        # Add default headers
        api_key = os.getenv('API_KEY')
        if api_key:
            self.session.headers.update({'Authorization': f'Bearer {api_key}'})

    def get(self, endpoint, params=None, **kwargs):
        """Make a GET request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params, timeout=self.timeout, **kwargs)
        return response
