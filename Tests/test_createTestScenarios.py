from Page.EasyQAPage import EasyQAPage


def test_create_open_app_ui_scenario(driver, project_name):
    page = EasyQAPage(driver)

    target_title = "Open app UI scenario"
    target_owner = "QA automation"
    target_priority = "high"
    target_status = "Draft"
    target_release = "Sentence builder demo"
    target_description = "Verify that the sentence builder app opens from a scenario card."

    # 1. Warm up and navigate to the application
    page.navigate()

    # 2. Open the scenario creation form
    page.view_project_scenarios(project_name)

    # 3. Fill the scenario fields
    page.enter_scenario_title(target_title)
    page.enter_scenario_owner(target_owner)
    page.select_scenario_priority(target_priority)
    page.select_scenario_status(target_status)
    page.select_scenario_release(target_release)
    page.enter_scenario_description(target_description)

    # 4. Commit creation submission
    page.submit_form()

    # 5. UI validation check
    actual_text = page.get_created_scenario_text(target_title)
    assert target_title in actual_text, (
        f"Scenario verification failed! Title '{target_title}' missing from UI."
    )