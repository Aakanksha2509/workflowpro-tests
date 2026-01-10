class LoginPage:
    def __init__(self, page):
        self.page = page
        self.email_input = "#email"
        self.password_input = "#password"
        self.login_button = "#login-btn"
        self.dashboard_url = "https://app.workflowpro.com/dashboard"

    def login(self, email, password):
        """Logs in the user and waits for the dashboard page."""
        self.page.fill(self.email_input, email)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)
        # Wait until the dashboard URL loads
        self.page.wait_for_url(self.dashboard_url, timeout=15000)

    def is_login_error_visible(self):
        """Returns True if login error message appears."""
        return self.page.locator(".login-error").is_visible()
