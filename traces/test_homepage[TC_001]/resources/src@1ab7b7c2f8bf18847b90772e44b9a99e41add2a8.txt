import pytest
from pages.base_page import BasePage
from pages.home_page import HomePage
from beanFactory.homePageBeanFactory import HomePageBeanFactory  # your BeanFactory class

# Instantiate the BeanFactory
beanFactory = HomePageBeanFactory()

testCaseIDs = beanFactory.testCaseIDs

@pytest.mark.parametrize("testCaseID", testCaseIDs)
def test_homepage(page, testCaseID):
    base_page = BasePage(page)
    home = HomePage(page)

    row_data = base_page.get_test_data(beanFactory, testCaseID)

    title = row_data.get("titles")
    content = row_data.get("contents")

    print(f"\nRunning Test Case {testCaseID}: {title}")

    home.go_to_url()
    assert home.get_capabilities_text(title, content) is True
