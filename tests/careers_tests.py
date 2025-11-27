# tests/test_homepage.py
import pytest

from pages.base_page import BasePage
from pages.careers_page import CareersPage
from beanFactory.careersPageBeanFactory import CareersPageBeanFactory

beanFactory = CareersPageBeanFactory()
testCaseIDs = beanFactory.testCaseIDs


@pytest.mark.parametrize("testCaseID", testCaseIDs)
def test_careers_list_links(page, testCaseID):

    base_page = BasePage(page)
    careers = CareersPage(page)
    row_data = base_page.get_test_data(beanFactory, testCaseID)

    title = row_data.get("labels")
    link = row_data.get("links")

    print(f"\nRunning Test Case {testCaseID}: {title}")
    careers.go_to_url("/careers/")
    assert careers.get_capabilities_link(title, link) is True
