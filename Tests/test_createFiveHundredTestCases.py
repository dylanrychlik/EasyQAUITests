import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from Page.EasyQAPage import EasyQAPage

SCENARIO_TITLE = "Kid vocabulary stress test scenario"
TOTAL_CASES = 500

# Words from DefaultWordCatalog in dylanrychlik/Sentence_Builder; excluded from the new words.
DEFAULT_WORDS = {
	"beach", "child", "city", "dog", "man", "woman", "cat", "eat", "make", "guess",
	"find", "call", "buy", "break", "think", "listen", "long", "light", "funny", "i",
	"it", "different", "him", "her", "they", "them", "as", "have",
}

# Everyday words a typical 6-9 year old knows.
NEW_WORDS = """
apple banana orange grape lemon peach pear cherry melon berry
bread milk cheese butter egg pizza cookie cake candy soup
rice pasta carrot potato corn bean pea tomato onion salad
juice water tea cereal toast sandwich burger fries pie honey
horse cow pig sheep goat duck chicken rabbit mouse frog
fish bird bear lion tiger monkey zebra giraffe elephant snake
turtle spider bee ant butterfly worm whale shark dolphin crab
owl fox wolf deer squirrel puppy kitten pony lamb camel
mom dad baby brother sister friend teacher doctor farmer baker
nurse pilot king queen princess pirate clown robot giant fairy
house home room door window floor wall roof kitchen garden
bed chair table desk lamp clock mirror couch shelf rug
school class book pencil paper crayon marker eraser ruler bag
backpack lunch recess library story page letter number picture desk
car bus train plane boat truck bike ship rocket wagon
road street bridge hill mountain river lake ocean forest field
tree flower grass leaf rock sand mud snow rain wind
sun moon star cloud sky storm rainbow fire ice earth
red blue green yellow purple pink black white brown gray
big small tall short fast slow hot cold warm cool
happy sad angry silly sleepy hungry thirsty brave kind shy
loud quiet soft hard sweet sour clean dirty wet dry
new old young good bad nice pretty ugly strong weak
run jump walk swim climb skip hop dance crawl slide
play read write draw paint sing laugh smile cry shout
sit stand sleep wake wash brush kick throw catch hug
open close push pull carry drop lift fall turn spin
give take bring send show tell ask answer help share
look see hear smell taste touch feel know learn remember
want need like love hate wish hope try start stop
ball bat glove kite doll puzzle block toy game card
drum piano guitar bell whistle horn song music movie camera
shirt pants dress shoe sock hat coat glove scarf jacket
cup plate bowl fork spoon knife bottle basket box bucket
one two three four five six seven eight nine ten
monday tuesday friday sunday morning night today tomorrow week year
head hair face eye ear nose mouth tooth hand finger
arm leg foot knee toe back belly neck chin cheek
up down in out over under above below near far
here there left right front behind inside outside top bottom
and but or because with without for from to after
before now then soon always never again maybe very too
who what where when why how which some many few
park zoo farm store market beach_ball playground circus castle cave island
swing seesaw sandbox pool tent camp trail path gate fence
penny dollar coin money gift party birthday holiday balloon candle
spoon_rest pillow blanket towel soap comb toothbrush shower tub sink
ladder hammer nail saw shovel rope tape glue scissors string
tiger_cub wing feather nest egg_shell paw tail fur horn_toy shell
dragon unicorn monster ghost witch wizard knight hero princess_crown treasure
magic secret surprise dream wish_star adventure mystery race prize team
""".split()


def build_words():
	words = []
	seen = set(DEFAULT_WORDS)
	for word in NEW_WORDS:
		word = word.replace("_", " ")
		key = word.lower()
		if key not in seen:
			seen.add(key)
			words.append(word)
	return words[:TOTAL_CASES]


WORDS = build_words()


def build_test_case(word):
	title = f"Add the word {word}"
	return {
		"title": title,
		"preconditions": "The Sentence Builder app is open and the word dictionary is visible.",
		"steps": f"Add the new word '{word}' to the dictionary and select it.",
		"expected_result": f"The word '{word}' appears in the dictionary and can be selected.",
	}


def test_word_list_has_five_hundred_unique_new_words():
	assert len(WORDS) == TOTAL_CASES
	assert len({w.lower() for w in WORDS}) == TOTAL_CASES
	assert not ({w.lower() for w in WORDS} & DEFAULT_WORDS)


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
		"Stress test: 500 test cases for new kid-friendly words outside the default dictionary."
	)
	page.submit_form()

	yield page
	driver.quit()


@pytest.fixture(scope="module", autouse=True)
def open_scenario_once(stress_page, project_name):
	"""Open scenario once at module start, reuse for all test cases."""
	stress_page.view_project_scenario(project_name, SCENARIO_TITLE)


@pytest.mark.parametrize("word", WORDS, ids=[f"{i + 1:03d}-{w}" for i, w in enumerate(WORDS)])
def test_create_word_test_case(stress_page, word):
	test_case = build_test_case(word)
	stress_page.create_test_case(**test_case)

	actual_text = stress_page.get_created_test_case_text(test_case["title"])
	assert test_case["title"] in actual_text, (
		f"Test case verification failed! Title '{test_case['title']}' missing from UI."
	)
