import pytest
import sys
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture(scope="session")
def project_name():
    return "Sentence builder"


def pytest_collection_modifyitems(items):
    file_order = {
        "test_createProject.py": 0,
        "test_createRelase.py": 1,
        "test_createTestScenarios.py": 2,
        "test_createFiveTestCases.py": 3,
        "test_CreateThreeTestRuns.py": 4,
        "test_createFiveHundredTestCases.py": 5,
    }
    items.sort(key=lambda item: file_order.get(os.path.basename(str(item.path)), len(file_order)))


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    # Disabling automation sandboxes prevents performance lag bottlenecks
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()
