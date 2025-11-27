from utils.excel_loader import ExcelLoader

class AboutUsPageBeanFactory:
    def __init__(self):
        self.BeanFactory = ExcelLoader(
            file_path="data/StratpointWebsiteTestData.xlsx",
            sheet_name="AboutPage"
        )

        self.testCaseIDs = self.BeanFactory.TestID()
        self.labels = self.BeanFactory.Label()
        self.contents = self.BeanFactory.Content()
