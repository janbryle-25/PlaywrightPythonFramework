class ContactUsLocators:
    def __init__(self, page):
        # Text fields
        self.name_textfield = page.get_by_id("name")
        self.email_textfield = page.get_by_id("email")
        self.phone_textfield = page.get_by_id("contact_number")
        self.company_textfield = page.get_by_id("company")
        self.job_title_textfield = page.get_by_id("job_title")
        self.subject_textfield = page.get_by_id("subject")
        self.message_textfield = page.get_by_id("message")

        # Dropdown
        self.inquiry_dropdown = page.get_by_id("recipientDropdown")
        # Select the 3rd option (index 2) in the dropdown
        self.services_option = self.inquiry_dropdown.locator("option").nth(2)

        # Checkbox
        self.privacy_checkbox = page.get_by_role("checkbox", name="privacy_checkbox")

        # Submit button
        self.submit_button = page.locator("//input[@type='submit' and @value='send']")
