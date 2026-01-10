import requests

class APIClient:
    def __init__(self, base_url, token, tenant_id):
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {token}",
            "X-Tenant-ID": tenant_id
        }

    def create_project(self, data):
        """Create a project via API."""
        response = requests.post(f"{self.base_url}/api/v1/projects", json=data, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_projects(self):
        """Fetch all projects for the tenant."""
        response = requests.get(f"{self.base_url}/api/v1/projects", headers=self.headers)
        response.raise_for_status()
        return response.json()
