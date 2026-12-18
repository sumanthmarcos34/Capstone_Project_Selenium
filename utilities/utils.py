from openpyxl import load_workbook


class Utils:
    @staticmethod
    def read_data():
        sheet = load_workbook("testdata/TestData.xlsx").active
        user_id = sheet["B1"].value
        password = sheet["B2"].value
        return user_id, password
