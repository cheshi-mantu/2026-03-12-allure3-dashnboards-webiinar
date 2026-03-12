import allure
import pytest

@allure.story("smoking pytest and assertions with allure report")
@allure.feature("tuple assertion")
@allure.label("layer", "integration")
@allure.title("Assert a tuple and test will fail")
@allure.severity(allure.severity_level.TRIVIAL)
def test_failing():
    with allure.step("Assert tuple 1,2,3 versus tuple 1,2,3"):
        assert (1, 2, 3) == (1, 2, 3)

@allure.story("smoking pytest and assertions with allure report")
@allure.feature("tuple assertion")
@allure.label("layer", "integration")
@allure.title("Assert a string and test will fail")
@allure.severity(allure.severity_level.BLOCKER)
def test_failing_strings():
    with allure.step("Assert string 'tra-tata' versus string 'trata-ta'"):
        assert "tra-tata" == "trata-ta"

@allure.story("smoking pytest and assertions with allure report")
@allure.feature("in assertion")
@allure.label("layer", "integration")
@allure.title("Assert a string and test will pass")
@allure.severity(allure.severity_level.TRIVIAL)
def test_failing_array():
    with allure.step("Assert 1 is in the list [1,2,3]"):
        assert 1 in [1,2,3]