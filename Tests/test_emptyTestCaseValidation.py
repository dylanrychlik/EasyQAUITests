from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from Page.EasyQAPage import EasyQAPage


def test_empty_test_case_submission_is_rejected(driver, project_name):
    page = EasyQAPage(driver)

    page.navigate()
    page.view_project_scenario(project_name, "Open app UI scenario")
    initial_count = page.get_test_case_count()
    page.open_create_test_case_form()

    page.wait.until(EC.element_to_be_clickable(page.TEST_CASE_SAVE)).click()

    try:
        WebDriverWait(page.driver, 10).until(
            lambda _: page.get_test_case_count() > initial_count
        )
    except TimeoutException:
        pass

    final_count = page.get_test_case_count()
    assert final_count == initial_count, (
        "Empty test case submission succeeded; the test case count increased."
    )
