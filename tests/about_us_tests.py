import pytest
from pages.base_page import BasePage
from pages.about_us_page import AboutUsPage
from beanFactory.aboutUsPageBeanFactory import AboutUsPageBeanFactory  # your BeanFactory class

# Instantiate the BeanFactory
beanFactory = AboutUsPageBeanFactory()

testCaseIDs = beanFactory.testCaseIDs

@pytest.mark.parametrize("testCaseID", testCaseIDs)
def test_about_us_verification(page, testCaseID):
    base_page = BasePage(page)
    about_us = AboutUsPage(page)

    row_data = base_page.get_test_data(beanFactory, testCaseID)

    label = row_data.get("labels")
    content = row_data.get("contents")

    print(f"\nRunning Test Case {testCaseID}: {label}")

    about_us.go_to_url("/about-us/")
    assert about_us.get_core_values_text(label, content) is True
