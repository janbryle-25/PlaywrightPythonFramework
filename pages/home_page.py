# pages/home_page.py
from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators

class HomePage(BasePage):


    def get_capabilities_text(self, expected_title: str, expected_content: str) -> bool:

        home = HomePageLocators(self.page)
        sections = {
            "Software": (home.software_title, home.software_content),
            "Quality Assurance": (home.qa_title, home. qa_content),
            "Cloud": (home.cloud_title, home.cloud_content),
            "Data": (home.data_title, home.data_content),
            "Labs": (home.labs_title, home.labs_content),
        }

        if expected_title not in sections:
            raise ValueError(f"Unsupported title: {expected_title}")

        title_locator, content_locator = sections[expected_title]

        actual_title = self.get_element_text(title_locator)
        actual_content = self.get_element_text(content_locator)

        title_match = expected_title == actual_title
        content_match = expected_content == actual_content

        return title_match and content_match
