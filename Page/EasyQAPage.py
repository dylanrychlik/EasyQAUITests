import time
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys

class EasyQAPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.url = "https://easyqa-test.onrender.com/"

        self.CREATE_BTN = (By.XPATH, "//button[normalize-space()='New Project']")
        self.RELEASE = (By.XPATH, "//button[normalize-space()='Releases']")
        self.SCENARIOS = (By.XPATH, "//button[normalize-space()='Scenarios']")
        self.CREATE_RELASE = (By.XPATH, "//button[normalize-space()='New Release']")
        self.CREATE_TEST_SCENARIO = (By.XPATH, "//button[normalize-space()='Quick Add Scenario']")
        self.SCENARIO_HEADING = (By.XPATH, "//h3[normalize-space()='Create scenario']")

        self.TITLE_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Project name']/following::input[1]")
        self.DESC_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Description']/following::textarea[1]")
        self.SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Save']")
        self.NAME_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Name']/following::input[1]")
        self.VERSION_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Version']/following::input[1]")
        self.STATUS_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Status']/following::select[1]")
        self.DATE_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Target date']/following::input[1]")
        self.REALEASE_DESC_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Description']/following::textarea[1]")

        self.SCENARIO_TITLE_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Title']/following::input[1]")
        self.SCENARIO_OWNER_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Owner']/following::input[1]")
        self.SCENARIO_PRIORITY_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Priority']/following::select[1]")
        self.SCENARIO_STATUS_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Status']/following::select[1]")
        self.SCENARIO_RELEASE_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Release']/following::select[1]")
        self.SCENARIO_DESC_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Description']/following::textarea[1]")

        self.CREATE_TEST_CASE = (By.XPATH, "//button[contains(., 'Quick Add Test Case')]")
        self.TEST_CASE_HEADING = (By.XPATH, "//h3[normalize-space()='Create test case']")
        self.TEST_CASE_TITLE_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Title']/following::input[1]")
        self.TEST_CASE_PRECONDITIONS_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Preconditions']/following::textarea[1]")
        self.TEST_CASE_STEPS_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Steps']/following::textarea[1]")
        self.TEST_CASE_EXPECTED_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Expected result']/following::textarea[1]")
        self.TEST_CASE_PRIORITY_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Priority']/following::select[1]")
        self.TEST_CASE_AUTOMATION_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Automation']/following::select[1]")
        self.TEST_CASE_SAVE = (By.XPATH, "//button[normalize-space()='Save' and ancestor::*[.//h3[normalize-space()='Create test case']]][last()]")
        self.TEST_CASE_FORM_SETTLE_SECONDS = 0.5

        self.TEST_RUNS = (By.XPATH, "//button[normalize-space()='Test Runs']")
        self.CREATE_TEST_RUN = (By.XPATH, "//button[normalize-space()='New Test Run']")
        self.TEST_RUN_HEADING = (By.XPATH, "//h3[normalize-space()='Create test run']")
        self.TEST_RUN_NAME_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Name']/following::input[1]")
        self.TEST_RUN_STATUS_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Status']/following::select[1]")
        self.TEST_RUN_RELEASE_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Release']/following::select[1]")
        self.TEST_RUN_DESC_INPUT = (By.XPATH, "//*[@role='dialog']//*[normalize-space()='Description']/following::textarea[1]")
        self.TEST_RUN_SAVE = (By.XPATH, "//button[normalize-space()='Save' and ancestor::*[.//h3[normalize-space()='Create test run']]][last()]")


      
    def navigate(self):
        """Navigates to the application URL and waits for frontend assets to load."""
        print(f"Navigating to {self.url}...")
        self.driver.get(self.url)
        time.sleep(4)

    def hover_and_click(self, locator):
        """Scrolls safely to an element using proper JS index referencing, hovers, and clicks."""
        element = self.wait.until(EC.presence_of_element_located(locator))
        
        # FIXED: Corrected arguments array index referencing syntax
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.3)
        
        actions = ActionChains(self.driver)
        actions.move_to_element(element).pause(0.2).click().perform()
        time.sleep(0.3)

    def safe_type(self, locator, text):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.2)
        element.click()
        element.clear()
        time.sleep(0.2)

        for char in text:
            element.send_keys(char)
            time.sleep(0.02)
        time.sleep(0.2)

    def normalize_date(self, value):
        text = str(value).strip()
        if len(text) == 10 and text[4] == "-" and text[7] == "-":
            try:
                return datetime.strptime(text, "%Y-%m-%d").strftime("%m/%d/%Y")
            except ValueError:
                return text
        return text

    def click_create_project(self):
        self.wait.until(EC.element_to_be_clickable(self.CREATE_BTN)).click()
    
    def project_button(self, project_name):
        return (By.XPATH, f"//button[.//*[normalize-space()='{project_name}']]")

    def view_project(self, project_name):
        project_locator = self.project_button(project_name)
        project_element = self.wait.until(EC.visibility_of_element_located(project_locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", project_element)
        time.sleep(0.5)
        self.wait.until(EC.element_to_be_clickable(project_locator)).click()

    def view_project_releases(self, project_name):
        self.view_project(project_name)
        self.wait.until(EC.element_to_be_clickable(self.RELEASE)).click()
        self.wait.until(EC.element_to_be_clickable(self.CREATE_RELASE)).click()

    def open_scenarios_tab(self, project_name):
        self.view_project(project_name)
        self.wait.until(EC.element_to_be_clickable(self.SCENARIOS)).click()

    def view_project_scenarios(self, project_name):
        self.open_scenarios_tab(project_name)
        print("Clicking 'Quick Add Scenario'...")
        quick_add = self.wait.until(EC.element_to_be_clickable(self.CREATE_TEST_SCENARIO))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", quick_add)
        quick_add.click()
        self.wait.until(EC.visibility_of_element_located(self.SCENARIO_HEADING))

    def view_project_scenario(self, project_name, scenario_title):
        self.open_scenarios_tab(project_name)
        print(f"Opening scenario: '{scenario_title}'...")
        scenario_button = (By.XPATH, f"//tr//button[normalize-space()='{scenario_title}']")
        scenario_element = self.wait.until(EC.element_to_be_clickable(scenario_button))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", scenario_element)
        scenario_element.click()
        self.wait.until(EC.visibility_of_element_located(self.CREATE_TEST_CASE))

    def view_project_test_runs(self, project_name):
        self.view_project(project_name)
        self.wait.until(EC.element_to_be_clickable(self.TEST_RUNS)).click()

    def open_create_test_run_form(self):
        create_button = self.wait.until(EC.element_to_be_clickable(self.CREATE_TEST_RUN))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            create_button,
        )
        create_button.click()
        self.wait.until(EC.visibility_of_element_located(self.TEST_RUN_HEADING))
        print("Create test run window is open.")
        time.sleep(2)

    def create_test_run(self, name, description, status="not_started", release="Sentence builder demo"):
        self.open_create_test_run_form()
        self.click_and_type_test_case_field(self.TEST_RUN_NAME_INPUT, name)
        self.click_and_type_test_case_field(self.TEST_RUN_DESC_INPUT, description)

        for locator, value in (
            (self.TEST_RUN_STATUS_INPUT, status),
            (self.TEST_RUN_RELEASE_INPUT, release),
        ):
            select_element = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                select_element,
            )
            time.sleep(0.5)
            select_element.click()
            Select(select_element).select_by_visible_text(value)

        save_button = self.wait.until(EC.element_to_be_clickable(self.TEST_RUN_SAVE))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            save_button,
        )
        save_button.click()
        self.wait.until(EC.invisibility_of_element_located(self.TEST_RUN_HEADING))

    def get_created_test_run_text(self, name):
        locator = (By.XPATH, f"//*[self::div or self::h3][contains(normalize-space(), '{name}')]")
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def open_create_test_case_form(self):
        create_button = self.wait.until(EC.element_to_be_clickable(self.CREATE_TEST_CASE))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            create_button,
        )
        create_button.click()

        self.wait.until(EC.visibility_of_element_located(self.TEST_CASE_HEADING))
        print("Create test case window is open.")
        time.sleep(self.TEST_CASE_FORM_SETTLE_SECONDS)

    def click_and_type_test_case_field(self, locator, value):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element,
        )
        time.sleep(0.2)
        print(f"Clicking test-case field: {locator[1]}")
        element.click()
        time.sleep(0.1)
        element.clear()
        element.send_keys(value)
        self.wait.until(lambda driver: element.get_attribute("value") == value)

    def create_test_case(self, title, preconditions, steps, expected_result, priority="medium", automation="not_automated"):
        self.open_create_test_case_form()
        self.click_and_type_test_case_field(self.TEST_CASE_TITLE_INPUT, title)
        self.click_and_type_test_case_field(self.TEST_CASE_PRECONDITIONS_INPUT, preconditions)
        self.click_and_type_test_case_field(self.TEST_CASE_STEPS_INPUT, steps)
        self.click_and_type_test_case_field(self.TEST_CASE_EXPECTED_INPUT, expected_result)

        for locator, value in (
            (self.TEST_CASE_PRIORITY_INPUT, priority),
            (self.TEST_CASE_AUTOMATION_INPUT, automation),
        ):
            select_element = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
            time.sleep(0.2)
            print(f"Clicking test-case select before choosing: {value}")
            select_element.click()
            Select(select_element).select_by_visible_text(value)

        save_button = self.wait.until(EC.element_to_be_clickable(self.TEST_CASE_SAVE))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", save_button)
        self.driver.execute_script("arguments[0].click();", save_button)
        self.wait.until(EC.invisibility_of_element_located(self.TEST_CASE_HEADING))

    def get_test_case_count(self):
        locator = (By.XPATH, "//h4[normalize-space()='Test Cases']/following-sibling::p[1]")
        text = self.wait.until(EC.visibility_of_element_located(locator)).text
        return int(text.split()[0])

    def wait_for_test_case_count(self, expected):
        locator = (By.XPATH, "//h4[normalize-space()='Test Cases']/following-sibling::p[1]")
        expected_text = f"{expected} test case(s)"
        self.wait.until(
            lambda driver: driver.find_element(*locator).text.strip() == expected_text
        )

    def get_created_test_case_text(self, title):
        locator = (By.XPATH, f"//tr[.//th[normalize-space()='{title}']]")
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def enter_title(self, title):
        print("Typing project title...")
        self.safe_type(self.TITLE_INPUT, title)
        
    def enter_name(self, name):
        print("Typing project name...")
        self.safe_type(self.NAME_INPUT, name)
        
        
    def enter_version(self, version):
        print("Typing project version...")
        self.safe_type(self.VERSION_INPUT, version)
        
    def enter_click_status(self):
        status_element = self.wait.until(EC.element_to_be_clickable(self.STATUS_INPUT))
        select = Select(status_element)
        select.select_by_visible_text("active")

        
    def enter_date(self, date):
        print("Setting project date...")
        date_element = self.wait.until(EC.visibility_of_element_located(self.DATE_INPUT))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", date_element)
        time.sleep(0.2)

        date_element.click()
        time.sleep(0.5)

        self.driver.execute_script(
            """
            const input = arguments[0];
            if (typeof input.showPicker === 'function') {
                try { input.showPicker(); } catch (e) {}
            }
            """,
            date_element,
        )
        time.sleep(0.5)

        actions = ActionChains(self.driver)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(0.2)
        actions.send_keys(Keys.TAB).perform()
        time.sleep(0.2)
        actions.send_keys(Keys.ENTER).perform()
        time.sleep(0.3)

        description_element = self.wait.until(EC.presence_of_element_located(self.REALEASE_DESC_INPUT))
        self.driver.execute_script("arguments[0].click(); arguments[0].focus();", description_element)
        time.sleep(0.2)
    def enter_release_description(self, description):
        print("Typing project release description...")
        self.safe_type(self.REALEASE_DESC_INPUT, description)

    def enter_scenario_title(self, title):
        print("Typing scenario title...")
        self.safe_type(self.SCENARIO_TITLE_INPUT, title)

    def enter_scenario_owner(self, owner):
        print("Typing scenario owner...")
        self.safe_type(self.SCENARIO_OWNER_INPUT, owner)

    def select_scenario_priority(self, priority):
        select = Select(self.wait.until(EC.element_to_be_clickable(self.SCENARIO_PRIORITY_INPUT)))
        select.select_by_visible_text(priority)

    def select_scenario_status(self, status):
        select = Select(self.wait.until(EC.element_to_be_clickable(self.SCENARIO_STATUS_INPUT)))
        select.select_by_visible_text(status)

    def select_scenario_release(self, release):
        select = Select(self.wait.until(EC.element_to_be_clickable(self.SCENARIO_RELEASE_INPUT)))
        select.select_by_visible_text(release)

    def enter_scenario_description(self, description):
        print("Typing scenario description...")
        self.safe_type(self.SCENARIO_DESC_INPUT, description)

    def enter_description(self, description):
        print("Typing project description...")
        self.safe_type(self.DESC_INPUT, description)

    def submit_form(self):
        print("Clicking 'Save' button...")
        self.hover_and_click(self.SUBMIT_BTN)
        time.sleep(2)

    def get_created_project_text(self, project_name):
        return self.wait.until(
            EC.visibility_of_element_located(self.project_button(project_name))
        ).text

    def get_created_release_text(self, release_name):
        locator = (By.XPATH, f"//h3[normalize-space()='{release_name}']")
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def get_created_scenario_text(self, title):
        locator = (By.XPATH, f"//tr[.//button[normalize-space()='{title}']]")
        return self.wait.until(EC.visibility_of_element_located(locator)).text