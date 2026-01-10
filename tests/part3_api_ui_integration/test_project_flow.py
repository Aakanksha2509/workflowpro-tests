# Step 1: API create
project = api.create_project(name="Tenant Test")
assert project.status_code == 201

# Step 2: UI verify
login_page.login(user)
dashboard = DashboardPage(driver)
assert dashboard.is_project_visible("Tenant Test")

# Step 3: Tenant isolation
login_page.logout()
login_page.login(other_tenant_user)
assert not dashboard.is_project_visible("Tenant Test")
