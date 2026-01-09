# WorkflowPro Test Automation Repository

## Overview
This repository contains automation tests for **WorkflowPro**, a B2B SaaS project management platform.  
It is designed to cover three main parts of testing:

1. **Part 1: Flaky Test Fixes**
   - Fixed flaky login and multi-tenant access tests.
   - Includes proper waits, headless browser support, and dynamic content handling.

2. **Part 2: Test Framework Design**
   - Implements a reusable automation framework using **Page Object Model (POM)**, **API client**, and **configuration management**.
   - Supports multiple environments, browsers, and tenant-based testing.

3. **Part 3: API + UI Integration Tests**
   - End-to-end test flow:
     - Create a project via API.
     - Verify project in web UI.
     - Verify project accessibility on mobile.
     - Ensure tenant isolation between companies.

---

## Folder Structure

workflowpro-tests/
├── README.md # Project overview and instructions
├── requirements.txt # Python dependencies
├── pytest.ini # Pytest configuration (markers, reports)
├── tests/ # Test scripts
│ ├── part1_flaky_fix/ # Flaky test fixes
│ │ ├── test_login_flaky_fix.py
│ │ └── test_multi_tenant_flaky_fix.py
│ ├── part2_framework_design/ # Framework usage examples
│ │ └── example_tests.py
│ └── part3_api_ui_integration/ # API + UI + tenant isolation tests
│ └── test_project_flow.py
├── pages/ # Page Object Models for UI
│ ├── login_page.py
│ └── dashboard_page.py
├── utils/ # Utility scripts
│ ├── api_client.py
│ ├── config.py
│ └── data_loader.py
├── test_data/ # JSON/CSV test data files
│ └── sample_project.json
└── reports/ # Test execution reports (HTML, JUnit XML, Allure)

yaml
Copy code

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/workflowpro-tests.git
cd workflowpro-tests
2. Install dependencies
bash
Copy code
pip install -r requirements.txt
playwright install
3. Configure Environment
Open utils/config.py

Set the appropriate environment URLs, tenant IDs, and API tokens

python
Copy code
ENVIRONMENTS = {
    "staging": {"base_url": "https://staging.workflowpro.com", "tenant_ids": {"company1": 1, "company2": 2}},
    "prod": {"base_url": "https://app.workflowpro.com", "tenant_ids": {"company1": 1, "company2": 2}}
}
BROWSERS = ["chromium", "firefox", "webkit"]
4. Add Test Data
Example JSON file: test_data/sample_project.json

json
Copy code
{
  "name": "Automation Test Project",
  "description": "Created via automated test",
  "team_members": ["user1", "user2"]
}
Running Tests
Run all tests
bash
Copy code
pytest tests/ --html=reports/report.html --self-contained-html --junitxml=reports/junit.xml
Run tests by part
bash
Copy code
# Part 1 - Flaky test fixes
pytest tests/part1_flaky_fix/

# Part 2 - Framework examples
pytest tests/part2_framework_design/

# Part 3 - API + UI Integration
pytest tests/part3_api_ui_integration/
Run specific test file
bash
Copy code
pytest tests/part1_flaky_fix/test_login_flaky_fix.py
Reports
HTML Report: reports/report.html — human-readable test summary

JUnit XML: reports/junit.xml — for CI/CD integration

Allure Reports (Optional): reports/allure/ — interactive dashboard for detailed analysis

Generate Allure Report

bash
Copy code
pytest tests/ --alluredir=reports/allure
allure serve reports/allure
Page Object Model (POM)
pages/login_page.py → Encapsulates login page actions.

pages/dashboard_page.py → Encapsulates dashboard actions like verifying projects and tenant isolation.

Benefit: Tests are easier to maintain. If a UI selector changes, update only the POM, not every test.

Utilities
utils/api_client.py → Handles all API interactions.

utils/config.py → Stores environment variables, tenant IDs, and browser configurations.

utils/data_loader.py → Loads test data from JSON/CSV files.

Benefit: Reusable, clean, and reduces code duplication in tests.

CI/CD Integration
Example GitHub Actions snippet:

yaml
Copy code
- name: Run Tests
  run: pytest tests/ --html=reports/report.html --junitxml=reports/junit.xml

- name: Upload Test Report
  uses: actions/upload-artifact@v3
  with:
    name: test-report
    path: reports/
Reports can be archived automatically and used for pipeline pass/fail verification.

Notes / Best Practices
Keep test data separate from test scripts (test_data/ folder).

Use POM for all UI interactions (pages/ folder).

Use utils/api_client.py for all API calls.

Always use explicit waits for dynamic elements.

Archive reports in CI/CD pipelines for traceability.

Ensure multi-tenant tests verify proper data isolation.

