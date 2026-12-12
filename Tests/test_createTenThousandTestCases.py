import os
from datetime import datetime

import pytest
from better_profanity import profanity
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from wordfreq import top_n_list

from Page.EasyQAPage import EasyQAPage
from Tests.test_createFiveHundredTestCases import DEFAULT_WORDS, WORDS as FIVE_HUNDRED_WORDS

# A timestamp keeps each run's scenario (and its test case counter) separate from earlier runs.
SCENARIO_TITLE = f"Non-verbal 9 year old vocabulary scale {datetime.now():%Y-%m-%d %H%M}"
TOTAL_CASES = int(os.environ.get("STRESS_TOTAL_CASES", "10000"))
# Words already proven by the 1000-case batch; this run builds on top of them.
BASELINE_COUNT = 1000

profanity.load_censor_words()


def build_candidate_words():
	"""Most common English words, minus the default dictionary and the 500-case words."""
	seen = set(DEFAULT_WORDS) | {w.lower() for w in FIVE_HUNDRED_WORDS}
	words = []
	for word in top_n_list("en", 60000):
		if len(word) < 2 or not (word.isascii() and word.isalpha()):
			continue
		if word in seen or profanity.contains_profanity(word):
			continue
		seen.add(word)
		words.append(word)
		if len(words) == BASELINE_COUNT + TOTAL_CASES:
			break
	return words


CANDIDATES = build_candidate_words()
BASELINE_WORDS = CANDIDATES[:BASELINE_COUNT]
WORDS = CANDIDATES[BASELINE_COUNT:]


def build_test_case(word):
	return {
		"title": f"Add the word {word}",
		"preconditions": (
			"A non-verbal 9 year old child is using the Sentence Builder app "
			"and the word dictionary is visible."
		),
		"steps": f"Add the new word '{word}' to the dictionary and select it.",
		"expected_result": f"The word '{word}' appears in the dictionary and the app speaks it aloud when selected.",
	}


def test_word_list_has_twenty_thousand_unique_new_words():
	lowered = [w.lower() for w in WORDS]
	known = set(DEFAULT_WORDS) | {w.lower() for w in FIVE_HUNDRED_WORDS} | set(BASELINE_WORDS)
	assert len(WORDS) == TOTAL_CASES
	assert len(set(lowered)) == TOTAL_CASES
	assert not (set(lowered) & known)


@pytest.fixture(scope="module")
def stress_page(project_name):
	options = webdriver.ChromeOptions()
	options.add_argument("--start-maximized")
	options.add_argument("--disable-gpu")
	options.add_argument("--no-sandbox")
	options.add_argument("--disable-dev-shm-usage")
	driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

	page = EasyQAPage(driver)
	page.navigate()
	page.view_project_scenarios(project_name)
	page.enter_scenario_title(SCENARIO_TITLE)
	page.enter_scenario_owner("QA automation")
	page.select_scenario_priority("high")
	page.select_scenario_status("Draft")
	page.select_scenario_release("Sentence builder demo")
	page.enter_scenario_description(
		f"Scale test: {TOTAL_CASES} test cases of new everyday words for a non-verbal 9 year old "
		f"using the Sentence Builder app, built on the default dictionary, the 500 word test "
		f"and the {BASELINE_COUNT} word baseline."
	)
	page.submit_form()

	yield page
	page.driver.quit()


@pytest.fixture(scope="module", autouse=True)
def open_scenario_once(stress_page, project_name):
	stress_page.view_project_scenario(project_name, SCENARIO_TITLE)


def recover(page, project_name):
	"""Reload the app and reopen the scenario after a browser or network hiccup."""
	page.navigate()
	page.view_project_scenario(project_name, SCENARIO_TITLE)


@pytest.mark.parametrize("word", WORDS, ids=[f"{BASELINE_COUNT + i + 1:05d}-{w}" for i, w in enumerate(WORDS)])
def test_create_word_test_case(stress_page, project_name, word):
	test_case = build_test_case(word)
	before = stress_page.get_test_case_count()

	for attempt in range(3):
		try:
			stress_page.create_test_case(**test_case)
			stress_page.wait_for_test_case_count(before + 1)
			return
		except Exception:
			if attempt == 2:
				raise
			recover(stress_page, project_name)
			# The case may have saved before the failure; do not create it twice.
			if stress_page.get_test_case_count() > before:
				return
