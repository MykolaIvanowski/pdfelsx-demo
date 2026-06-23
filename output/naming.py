# naming for pdf excel
class OutputNaming:
    @staticmethod
    def pdf_name(filename, part):
        return f"{filename}_part{part}.pdf"

    @staticmethod
    def excel_name(filename, part):
        return f"{filename}_part{part}.xlsx"
