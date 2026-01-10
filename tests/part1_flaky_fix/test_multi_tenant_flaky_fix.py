login_as_user(user_a)
projects = get_visible_projects()
assert all(project.tenant_id == user_a.tenant_id for project in projects)
