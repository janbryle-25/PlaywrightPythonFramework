class GlobalNavigationLocators:
    def __init__(self, page):
        self.contact_us_link = page.get_by_role("link", name = "Contact Us")
        self.about_us_link = page.locator("//ul[@id='top-menu']//li/a[@href='https://stratpoint.com/about-us/']")
        self.careers_link = page.get_by_role("link", name = "Careers")


