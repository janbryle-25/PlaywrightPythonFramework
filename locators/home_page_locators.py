class HomePageLocators:
    def __init__(self, page):
        # --- Software Section ---
        self.software_title = page.locator("//div[@id='software-dev']//h4")
        self.software_content = page.locator("//div[@id='software-dev']//p")

        # --- Quality Assurance Section ---
        self.qa_title = page.locator("//div[@id='qa']//h4")
        self.qa_content = page.locator("//div[@id='qa']//p")

        # --- Cloud Section ---
        self.cloud_title = page.locator("//div[@id='cloud']//h4")
        self.cloud_content = page.locator("//div[@id='cloud']//p")

        # --- Data Section ---
        self.data_title = page.locator("//div[@id='data']//h4")
        self.data_content = page.locator("//div[@id='data']//p")

        # --- Labs Section ---
        self.labs_title = page.locator("//div[@id='labs']//h4")
        self.labs_content = page.locator("//div[@id='labs']//p")
