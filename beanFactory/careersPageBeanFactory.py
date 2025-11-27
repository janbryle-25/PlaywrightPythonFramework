from utils.excel_loader import ExcelLoader

class CareersPageBeanFactory:
    def __init__(self):
        self.BeanFactory = ExcelLoader(
            file_path="data/StratpointWebsiteTestData.xlsx",
            sheet_name="CareersPage"
        )

        self.testCaseIDs = self.BeanFactory.TestID()
        self.labels = self.BeanFactory.Label()
        self.links = self.BeanFactory.Link()
