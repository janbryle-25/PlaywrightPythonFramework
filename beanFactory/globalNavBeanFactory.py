from utils.excel_loader import ExcelLoader

from utils.excel_loader import ExcelLoader  # adjust the import based on your project structure

class GlobalNavBeanFactory:
    def __init__(self):
        self.BeanFactory = ExcelLoader(
            file_path="data/StratpointWebsiteTestData.xlsx",
            sheet_name="GlobalNavigation"
        )
        # Preload the data
        self.labels = self.BeanFactory.Label()       # Locator names or labels
        self.links = self.BeanFactory.Link()     # Expected URLs or text
        self.testCaseIDs = self.BeanFactory.TestID() # Test case IDs

