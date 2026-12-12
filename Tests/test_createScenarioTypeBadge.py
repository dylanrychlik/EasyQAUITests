from uuid import uuid4

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from Page.EasyQAPage import EasyQAPage


@pytest.mark.parametrize("badge", ["regression", "acceptance", "smoke", "automation"])
def test_create_scenario_with_type_badge(driver, project_name, badge):
    page = EasyQAPage(driver)
    title = f"Scenario badge test {uuid4().hex[:8]}"

    page.navigate()
    page.view_project_scenarios(project_name)
    page.enter_scenario_title(title)
    page.enter_scenario_owner("QA automation")
    page.enter_scenario_description("Verify the scenario type badge.")
    badge_checkbox = (By.XPATH, f"//*[@role='dialog']//label[normalize-space()='{badge}']//input[@type='checkbox']")
    page.wait.until(EC.element_to_be_clickable(badge_checkbox)).click()
    page.submit_form()
    page.wait.until(EC.invisibility_of_element_located(page.SCENARIO_HEADING))

    page.navigate()
    page.open_scenarios_tab(project_name)
    board = (By.XPATH, "//button[normalize-space()='Scenario Board']")
    page.wait.until(EC.element_to_be_clickable(board)).click()
    scenario_badge = (
        By.XPATH,
        f"//article[.//button[normalize-space()='{title}']]//*[normalize-space()='{badge}']",
    )
    assert page.wait.until(EC.visibility_of_element_located(scenario_badge)).text == badge
