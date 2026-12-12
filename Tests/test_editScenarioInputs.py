import string
from uuid import uuid4

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

from Page.EasyQAPage import EasyQAPage


INPUTS = [
    pytest.param("0123456789", id="numbers"),
    pytest.param(string.ascii_lowercase, id="lowercase"),
    pytest.param(string.ascii_uppercase, id="uppercase"),
    *(pytest.param(char, id=f"special-{ord(char):02x}") for char in string.punctuation),
    pytest.param("' OR '1'='1' --", id="sql-injection"),
    pytest.param(
        "import unittest\n\nclass TestExample(unittest.TestCase):\n"
        "    def test_equal(self):\n        self.assertEqual(1, 1)",
        id="python-test",
    ),
    pytest.param(
        "class ExampleTest {\n    @Test void testEqual() {\n"
        "        assertEquals(1, 1);\n    }\n}",
        id="java-test",
    ),
    pytest.param(
        "class ExampleTest {\n    @Test fun testEqual() {\n"
        "        assertEquals(1, 1)\n    }\n}",
        id="kotlin-test",
    ),
    pytest.param(
        "TEST(ExampleTest, Equal) {\n    EXPECT_EQ(1, 1);\n}",
        id="cpp-test",
    ),
]

EDIT_BUTTON = (By.XPATH, "//button[normalize-space()='Edit Scenario']")
EDIT_HEADING = (By.XPATH, "//*[@role='dialog']//h3[normalize-space()='Edit scenario']")
EDIT_SAVE = (By.XPATH, "//*[@role='dialog']//button[normalize-space()='Save']")
EDIT_CANCEL = (By.XPATH, "//*[@role='dialog']//button[normalize-space()='Cancel']")


@pytest.fixture(scope="module")
def scenario_page(project_name):
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        page = EasyQAPage(driver)
        title = f"Scenario input test {uuid4().hex[:8]}"
        page.navigate()
        page.view_project_scenarios(project_name)
        page.enter_scenario_title(title)
        page.enter_scenario_owner("QA automation")
        page.enter_scenario_description("Scenario description input test.")
        page.submit_form()
        page.view_project_scenario(project_name, title)
        yield page, title
    finally:
        driver.quit()


@pytest.mark.parametrize("value", INPUTS)
def test_edit_scenario_description_inputs(scenario_page, value):
    page, title = scenario_page
    page.wait.until(EC.element_to_be_clickable(EDIT_BUTTON)).click()
    page.wait.until(EC.visibility_of_element_located(EDIT_HEADING))
    page.click_and_type_test_case_field(page.SCENARIO_DESC_INPUT, value)
    page.wait.until(EC.element_to_be_clickable(EDIT_SAVE)).click()
    page.wait.until(EC.invisibility_of_element_located(EDIT_HEADING))
    description_locator = (By.XPATH, f"//h3[normalize-space()='{title}']/following-sibling::p")
    page.wait.until(lambda driver: driver.find_element(*description_locator).get_attribute("textContent") == value)

    page.wait.until(EC.element_to_be_clickable(EDIT_BUTTON)).click()
    page.wait.until(EC.visibility_of_element_located(EDIT_HEADING))
    description = page.wait.until(EC.visibility_of_element_located(page.SCENARIO_DESC_INPUT))
    try:
        assert description.get_attribute("value") == value
    finally:
        page.wait.until(EC.element_to_be_clickable(EDIT_CANCEL)).click()
        page.wait.until(EC.invisibility_of_element_located(EDIT_HEADING))
