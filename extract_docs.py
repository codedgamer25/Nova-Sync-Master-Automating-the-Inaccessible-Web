import pypdf
import docx

def extract_pdf(pdf_path, txt_path):
    with open(pdf_path, 'rb') as f:
        reader = pypdf.PdfReader(f)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(text)

def extract_docx(docx_path, txt_path):
    doc = docx.Document(docx_path)
    text = "\n".join([p.text for p in doc.paragraphs])
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(text)

if __name__ == "__main__":
    try:
        extract_pdf('nova-act-ug.pdf', 'nova-act-ug.txt')
        print("PDF extracted.")
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        
    try:
        extract_docx('the project.docx', 'the_project.txt')
        print("Docx extracted.")
    except Exception as e:
        print(f"Error extracting Docx: {e}")
