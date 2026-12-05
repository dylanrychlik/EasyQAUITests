import pytest
from Page.EasyQAPage import EasyQAPage 

def test_create_easyqa_ui_project(driver, project_name):
    Page = EasyQAPage(driver)
    
    target_desc = "Soundboard/Sentence builder app to help non verbal autisic children communicate"
    
    # 1. Warm up and navigate to the application
    Page.navigate()
    
    # 2. Trigger the interaction form popup/view
    Page.click_create_project()
    
    # 3. Safe fill fields
    Page.enter_title(project_name)
    Page.enter_description(target_desc)
    
    # 4. Commit creation submission
    Page.submit_form()
    
    # 5. UI validation check
    actual_text = Page.get_created_project_text(project_name)
    assert project_name in actual_text, f"Created project '{project_name}' was not visible in the project list."
