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

        self.TITLE_INPUT = (By.XPATH, "//div[.//div[normalize-space()='Project name']]//input")
        self.DESC_INPUT = (By.XPATH, "//div[.//div[normalize-space()='Description']]//textarea")
        self.SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Save']")
        self.PROJECT_TEXT = (By.XPATH, "(//button[contains(., 'Sentence builder')])[1]")
        self.RELEASE_TEXT = (By.XPATH, "//*[contains(normalize-space(), 'Sentence builder demo')]")

        self.NAME_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Name']]//input")
        self.VERSION_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Version']]//input")
        self.STATUS_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Status']]//select")
        self.DATE_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Target date']]//input")
        self.REALEASE_DESC_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Description']]//textarea")

        self.SCENARIO_TITLE_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Title']]//input")
        self.SCENARIO_OWNER_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Owner']]//input")
        self.SCENARIO_PRIORITY_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Priority']]//select")
        self.SCENARIO_STATUS_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Status']]//select")
        self.SCENARIO_RELEASE_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Release']]//select")
        self.SCENARIO_DESC_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Description']]//textarea")

        self.CREATE_TEST_CASE = (By.XPATH, "//button[contains(., 'Quick Add Test Case')]")
        self.TEST_CASE_HEADING = (By.XPATH, "//h3[normalize-space()='Create test case']")
        self.TEST_CASE_TITLE_INPUT = (By.XPATH, "//label[normalize-space()='Title' or .//span[normalize-space()='Title']]//input")
        self.TEST_CASE_PRECONDITIONS_INPUT = (By.XPATH, "//label[normalize-space()='Preconditions' or .//span[normalize-space()='Preconditions']]//textarea")
        self.TEST_CASE_STEPS_INPUT = (By.XPATH, "//label[normalize-space()='Steps' or .//span[normalize-space()='Steps']]//textarea")
        self.TEST_CASE_EXPECTED_INPUT = (By.XPATH, "//label[normalize-space()='Expected result' or .//span[normalize-space()='Expected result']]//textarea")
        self.TEST_CASE_PRIORITY_INPUT = (By.XPATH, "//label[normalize-space()='Priority' or .//span[normalize-space()='Priority']]//select")
        self.TEST_CASE_AUTOMATION_INPUT = (By.XPATH, "//label[normalize-space()='Automation' or .//span[normalize-space()='Automation']]//select")
        self.TEST_CASE_SAVE = (By.XPATH, "//button[normalize-space()='Save' and ancestor::*[.//h3[normalize-space()='Create test case']]][last()]")
        self.TEST_CASE_FORM_SETTLE_SECONDS = 3

        self.TEST_RUNS = (By.XPATH, "//button[normalize-space()='Test Runs']")
        self.CREATE_TEST_RUN = (By.XPATH, "//button[normalize-space()='New Test Run']")
        self.TEST_RUN_HEADING = (By.XPATH, "//h3[normalize-space()='Create test run']")
        self.TEST_RUN_NAME_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Name']]//input")
        self.TEST_RUN_STATUS_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Status']]//select")
        self.TEST_RUN_RELEASE_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Release']]//select")
        self.TEST_RUN_DESC_INPUT = (By.XPATH, "//label[.//span[normalize-space()='Description']]//textarea")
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
    
    def view_sentence_builder_project(self):
        wait = WebDriverWait(self.driver, 15)

        print("Waiting for the Sentence builder project card...")
        project_element = wait.until(EC.visibility_of_element_located(self.PROJECT_TEXT))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", project_element)
        time.sleep(0.5)

        clickable_project = wait.until(EC.element_to_be_clickable(self.PROJECT_TEXT))
        print(f"Opening project: '{clickable_project.text}'")
        clickable_project.click()

        print("Opening the Releases tab...")
        release_tab = wait.until(EC.element_to_be_clickable(self.RELEASE))
        release_tab.click()

        print("Waiting for the New Release button...")
        time.sleep(1.0)
        create_button = wait.until(EC.presence_of_element_located(self.CREATE_RELASE))

        try:
            wait.until(EC.element_to_be_clickable(create_button)).click()
            print("Successfully opened the release form.")
        except Exception:
            print("Using a direct click fallback for the release form.")
            self.driver.execute_script("arguments[0].click();", create_button)

    def view_sentence_builder_scenarios(self):
        print("Waiting for the Sentence builder project card...")
        project_element = self.wait.until(EC.element_to_be_clickable(self.PROJECT_TEXT))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", project_element)
        project_element.click()

        print("Opening the Scenarios tab...")
        scenarios_tab = self.wait.until(EC.element_to_be_clickable(self.SCENARIOS))
        scenarios_tab.click()

        print("Opening the Create test scenario form...")
        create_scenario_button = self.wait.until(
            EC.element_to_be_clickable(self.CREATE_TEST_SCENARIO)
        )
        create_scenario_button.click()

    def view_sentence_builder_scenario(self, scenario_title):
        print(f"Opening scenario: '{scenario_title}'...")
        project_element = self.wait.until(EC.element_to_be_clickable(self.PROJECT_TEXT))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", project_element)
        project_element.click()

        self.wait.until(EC.element_to_be_clickable(self.SCENARIOS)).click()
        scenario_button = (By.XPATH, f"//article[.//button[normalize-space()='{scenario_title}']]//button[normalize-space()='{scenario_title}']")
        self.wait.until(EC.element_to_be_clickable(scenario_button)).click()

    def view_sentence_builder_test_runs(self):
        print("Opening the Sentence builder project...")
        project_element = self.wait.until(EC.element_to_be_clickable(self.PROJECT_TEXT))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            project_element,
        )
        project_element.click()

        print("Opening the Test Runs tab...")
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
        time.sleep(1)
        print(f"Clicking test-case field: {locator[1]}")
        element.click()
        time.sleep(0.3)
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
            time.sleep(1)
            print(f"Clicking test-case select before choosing: {value}")
            select_element.click()
            Select(select_element).select_by_visible_text(value)

        save_button = self.wait.until(EC.element_to_be_clickable(self.TEST_CASE_SAVE))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", save_button)
        self.driver.execute_script("arguments[0].click();", save_button)
        self.wait.until(EC.invisibility_of_element_located(self.TEST_CASE_HEADING))

    def get_created_test_case_text(self, title):
        locator = (By.XPATH, f"//*[self::article or self::div][contains(normalize-space(), '{title}')]")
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

    def get_created_project_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.PROJECT_TEXT)).text
    
    def get_created_project_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.RELEASE_TEXT)).text

    def get_created_scenario_text(self, title):
        locator = (By.XPATH, f"//article[.//button[normalize-space()='{title}']]")
        return self.wait.until(EC.visibility_of_element_located(locator)).text