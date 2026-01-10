class DashboardPage:
    def __init__(self, page):
        self.page = page
        self.project_card_selector = ".project-card"
        self.welcome_message_selector = ".welcome-message"

    def is_welcome_message_visible(self):
        """Check if the welcome message is visible."""
        return self.page.locator(self.welcome_message_selector).is_visible()

    def get_project_cards(self):
        """Returns all project card elements."""
        # Wait for at least one project to appear
        self.page.locator(self.project_card_selector).first.wait_for(state="visible", timeout=10000)
        return self.page.locator(self.project_card_selector).all()

    def is_project_visible(self, project_name):
        """Checks if a specific project is visible on the dashboard."""
        return self.page.locator(f"{self.project_card_selector}:has-text('{project_name}')").is_visible()
