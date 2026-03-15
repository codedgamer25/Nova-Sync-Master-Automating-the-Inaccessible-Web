import pypdf

def extract_pdf():
    reader = pypdf.PdfReader('nova-act-ug.pdf')
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    with open('pdf_text.txt', 'w', encoding='utf-8') as f:
        f.write(text)

if __name__ == "__main__":
    extract_pdf()
