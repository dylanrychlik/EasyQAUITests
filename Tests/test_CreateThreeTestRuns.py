from Page.EasyQAPage import EasyQAPage


def test_create_three_ui_test_runs(driver, project_name):
    page = EasyQAPage(driver)

    run_description = "Run the five Sentence Builder test cases to validate the app UI, description, word dictionary, sound playback, and scrolling behavior."
    test_runs = [
        "Open App UI Test Test Run-1",
        "Open App UI Test Test Run-2",
        "Open App UI Test Test Run-3",
    ]

    page.navigate()
    page.view_project_test_runs(project_name)

    for run_name in test_runs:
        page.create_test_run(
            name=run_name,
            description=run_description,
            status="not_started",
            release="Sentence builder demo",
        )
        actual_text = page.get_created_test_run_text(run_name)
        assert run_name in actual_text, (
            f"Test run verification failed! Name '{run_name}' missing from UI."
        )
