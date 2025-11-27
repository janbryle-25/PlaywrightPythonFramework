from utils.excel_loader import ExcelLoader

class HomePageBeanFactory:
    def __init__(self):
        self.BeanFactory = ExcelLoader(
            file_path="data/StratpointWebsiteTestData.xlsx",
            sheet_name="HomePage"
        )
        # Preload all column data
        self.testCaseIDs = self.BeanFactory.TestID()
        self.titles = self.BeanFactory.Title()
        self.contents = self.BeanFactory.Content()
