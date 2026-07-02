import PyPDF2

def read_pdf(file):

    text = ""

    reader = PyPDF2.PdfReader(file)

    for page in reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text