
class CareersPageLocators:
    def __init__(self, page):
        # Use get_by_text with exact=True
        self.account_manager_link = page.get_by_text("Account Manager", exact=True)
        self.ai_engineer_link = page.get_by_text("AI Engineer", exact=True)
        self.cloud_engineer_link = page.get_by_text("Cloud Engineer", exact=True)
        self.devops_engineer_link = page.get_by_text("DevOps Engineer", exact=True)
        self.delivery_manager_link = page.get_by_text("Delivery Manager", exact=True)
