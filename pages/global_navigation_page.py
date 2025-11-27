from pages.base_page import BasePage
from locators.global_navigation_locators import GlobalNavigationLocators

class GlobalNavigationPage(BasePage):

    def go_to_other_page(self, label: str, url: str) -> bool:
        nav = GlobalNavigationLocators(self.page)

        sections = {
            "Careers": nav.careers_link,
            "About": nav.about_us_link,
            "Contact Us": nav.contact_us_link,
        }

        if label not in sections:
            raise ValueError(f"Unsupported label: {label}")

        locator = sections[label]
        self.click_element(locator)

        # Assert URL after click
        assert url in self.page.url, f"Expected URL '{url}' not found in '{self.page.url}'"
        return True
