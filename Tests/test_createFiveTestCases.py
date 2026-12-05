from Page.EasyQAPage import EasyQAPage


def test_create_five_ui_test_cases(driver, project_name):
	page = EasyQAPage(driver)

	scenario_title = "Open app UI scenario"
	test_cases = [
		{
			"title": "Open the Sentence Builder app",
			"preconditions": "The Sentence Builder project is available and the scenario is open.",
			"steps": "Open the Sentence Builder app from the scenario card.",
			"expected_result": "The Sentence Builder app opens successfully.",
			"priority": "high",
			"automation": "planned",
		},
		{
			"title": "Render the app description",
			"preconditions": "The Sentence Builder app is open.",
			"steps": "View the application home screen.",
			"expected_result": "The application description renders without missing or overlapping text.",
		},
		{
			"title": "Render the word dictionary",
			"preconditions": "The Sentence Builder app is open.",
			"steps": "Open the default word dictionary.",
			"expected_result": "The word dictionary renders with its default word entries.",
		},
		{
			"title": "Play the default word sound",
			"preconditions": "The default word dictionary is visible.",
			"steps": "Select the default word and activate its play control.",
			"expected_result": "The selected default word plays an audible sound.",
			"priority": "high",
		},
		{
			"title": "Scroll through the default word list",
			"preconditions": "The default word dictionary contains enough entries to scroll.",
			"steps": "Scroll from the top to the bottom of the default word list.",
			"expected_result": "The entire default word list can be scrolled and the final entries are reachable.",
		},
	]

	page.navigate()
	page.view_project_scenario(project_name, scenario_title)

	for test_case in test_cases:
		page.create_test_case(**test_case)
		actual_text = page.get_created_test_case_text(test_case["title"])
		assert test_case["title"] in actual_text, (
			f"Test case verification failed! Title '{test_case['title']}' missing from UI."
		)
