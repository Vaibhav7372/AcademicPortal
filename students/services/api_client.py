import requests

class ExternalAPIClient:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    def get_users(self):
        response = requests.get(
            f"{self.BASE_URL}/users",
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    def get_user(self, user_id):
        response = requests.get(
            f"{self.BASE_URL}/users/{user_id}",
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    def create_post(self, payload):
        response = requests.post(
            f"{self.BASE_URL}/posts",
            json=payload,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    