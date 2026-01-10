from pages.login_page import LoginPage
from api.client import ProjectAPI

login_page = LoginPage(driver)
login_page.login(user, pass)

api = ProjectAPI(token)
response = api.create_project("Test Project")

assert login_page.is_project_visible("Test Project")
assert response.status_code == 201
