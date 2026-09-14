import pytest
from Page.EasyQAPage import EasyQAPage 

def test_create_sentence_builder_project(driver):
    Page = EasyQAPage(driver)
    
    target_title = "Sentence builder"
    target_desc = "Soundboard/Sentence builder app to help non verbal autisic children communicate"
    
    # 1. Warm up and navigate to the application
    Page.navigate()
    
    # 2. Trigger the interaction form popup/view
    Page.click_create_project()
    
    # 3. Safe fill fields
    Page.enter_title(target_title)
    Page.enter_description(target_desc)
    
    # 4. Commit creation submission
    Page.submit_form()
    
    # 5. UI validation check
    actual_text = Page.get_created_project_text()
    assert target_title in actual_text, f"Project verification failed! Title context text '{target_title}' missing from UI."
