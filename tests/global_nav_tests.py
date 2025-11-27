import pytest

from pages.base_page import BasePage
from pages.global_navigation_page import GlobalNavigationPage
from beanFactory.globalNavBeanFactory import GlobalNavBeanFactory

beanFactory = GlobalNavBeanFactory()
testCaseIDs = beanFactory.testCaseIDs


@pytest.mark.parametrize("testCaseID", testCaseIDs)
def test_global_navigation_links(page, testCaseID):

    base_page = BasePage(page)
    nav = GlobalNavigationPage(page)
    row_data = base_page.get_test_data(beanFactory, testCaseID)

    label = row_data.get("labels")
    link = row_data.get("links")

    nav.go_to_url()
    assert nav.go_to_other_page(label, link)
