class AboutUsPageLocators:
    def __init__(self, page):

        # --- Creativity Section ---
        self.creativity_label = page.locator("//h4/span[text()='Creativity']")
        self.creativity_content = page.locator("//h4[span[text()='Creativity']]/following-sibling::div//p")

        # --- Agility Section ---
        self.agility_label = page.locator("//h4/span[text()='Agility']")
        self.agility_content = page.locator("//h4[span[text()='Agility']]/following-sibling::div//p")

        # --- Reliability Section ---
        self.reliability_label = page.locator("//h4/span[text()='Reliability']")
        self.reliability_content = page.locator("//h4[span[text()='Reliability']]/following-sibling::div//p")

        # --- Evolution Section ---
        self.evolution_label = page.locator("//h4/span[text()='Evolution']")
        self.evolution_content = page.locator("//h4[span[text()='Evolution']]/following-sibling::div//p")
