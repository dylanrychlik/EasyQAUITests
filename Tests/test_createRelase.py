import pytest
from selenium.webdriver.support import expected_conditions as EC
from Page.EasyQAPage import EasyQAPage 

def test_create_release(driver, project_name):
    Page = EasyQAPage(driver)
    
    target_name = "Sentence builder demo"
    target_version = "1.0.0"
    target_date = "2026-07-13"
    
    target_desc= "Sentence builder demo prototype for production release"
    
    # 1. Warm up and navigate to the application
    Page.navigate()
    
    # 2. Trigger the interaction form popup/view
    
    # 3. Safe fill fields
    Page.view_project_releases(project_name)

    Page.enter_name(target_name)
    Page.enter_version(target_version)
    Page.enter_click_status()
    Page.enter_date(target_date)

    Page.enter_release_description(target_desc)
    
    # 4. Commit creation submission
    Page.submit_form()
    
    # 5. UI validation check
    actual_text = Page.get_created_release_text(target_name)
    assert target_name in actual_text, f"Project verification failed! Title context text '{target_name}' missing from UI."
