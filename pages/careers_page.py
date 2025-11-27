from playwright.sync_api import expect

from locators.careers_page_locators import CareersPageLocators
from pages.base_page import BasePage


class CareersPage(BasePage):


    def get_capabilities_link(self, expected_label: str, expected_link: str) -> bool:

        careers = CareersPageLocators(self.page)
        labels = {
            "Account Manager": careers.account_manager_link,
            "AI Engineer": careers.ai_engineer_link,
            "Cloud Engineer": careers.cloud_engineer_link,
            "DevOps Engineer": careers.devops_engineer_link,
            "Delivery Manager": careers.delivery_manager_link,
        }

        if expected_label not in labels:
            raise ValueError(f"Unsupported label: {expected_label}")

        locator = labels[expected_label]

        expect(locator).to_be_visible(timeout=5000)

        actual_label = self.get_element_text(locator)
        actual_link = self.get_element_link(locator)

        return actual_label == expected_label and actual_link == expected_link
