from uuid import uuid4

import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

from Page.EasyQAPage import EasyQAPage


@pytest.fixture(scope="module")
def page():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        yield EasyQAPage(driver)
    finally:
        driver.quit()


def assert_blank_submission_error(page, heading):
    dialog = (By.XPATH, f"//*[@role='dialog'][.//h3[normalize-space()='{heading}']]")
    save = (By.XPATH, f"{dialog[1]}//button[normalize-space()='Save']")
    page.wait.until(EC.element_to_be_clickable(save)).click()

    def visible_error(driver):
        messages = driver.find_elements(
            By.XPATH,
            "//*[@role='alert' or @aria-live='assertive']"
            " | //*[@role='dialog']//*[not(*) and ("
            "contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'required')"
            " or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'error')"
            " or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'cannot be blank')"
            " or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'must not be empty')"
            " or contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'please enter'))]",
        )
        if any(message.is_displayed() and message.text.strip() for message in messages):
            return True
        fields = driver.find_elements(By.XPATH, f"{dialog[1]}//input | {dialog[1]}//textarea")
        return any(
            field.is_displayed()
            and driver.execute_script(
                "return !arguments[0].validity.valid && !!arguments[0].validationMessage;",
                field,
            )
            for field in fields
        )

    try:
        WebDriverWait(page.driver, 5).until(visible_error)
    except TimeoutException:
        pytest.fail(f"{heading}: blank submission did not display a validation error.")
    assert page.driver.find_element(*dialog).is_displayed(), f"{heading}: form closed after blank submission."


def test_blank_project_shows_error(page):
    page.navigate()
    page.click_create_project()
    assert_blank_submission_error(page, "Create project")


def test_blank_scenario_shows_error(page, project_name):
    page.navigate()
    page.view_project_scenarios(project_name)
    assert_blank_submission_error(page, "Create scenario")


def test_blank_test_case_shows_error(page, project_name):
    title = f"Blank input validation {uuid4().hex[:8]}"
    page.navigate()
    page.view_project_scenarios(project_name)
    page.enter_scenario_title(title)
    page.enter_scenario_owner("QA automation")
    page.enter_scenario_description("Scenario for blank test case validation.")
    page.submit_form()
    page.view_project_scenario(project_name, title)
    page.open_create_test_case_form()
    assert_blank_submission_error(page, "Create test case")
