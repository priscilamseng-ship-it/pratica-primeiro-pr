from strutils import slugify


def test_basic_sentence():
    assert slugify("Hello World") == "hello-world"


def test_extra_spaces():
    assert slugify("  Hello   World  ") == "hello-world"


def test_special_characters():
    assert slugify("Café & Co.!") == "caf-co"
