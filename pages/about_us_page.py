from locators.about_us_page_locators import AboutUsPageLocators
from pages.base_page import BasePage


class AboutUsPage(BasePage):

    def get_core_values_text(self, expected_label: str, expected_content: str) -> bool:
        about = AboutUsPageLocators(self.page)
        sections = {
            "CREATIVITY": (about.creativity_label, about.creativity_content),
            "AGILITY": (about.agility_label, about.agility_content),
            "RELIABILITY": (about.reliability_label, about.reliability_content),
            "EVOLUTION": (about.evolution_label, about.evolution_content),
        }

        if expected_label not in sections:
            raise ValueError(f"Unsupported title: {expected_label}")

        label_locator, content_locator = sections[expected_label]

        actual_title = self.get_element_text(label_locator)
        actual_content = self.get_element_text(content_locator)

        label_match = expected_label == actual_title
        content_match = expected_content == actual_content

        return label_match and content_match
