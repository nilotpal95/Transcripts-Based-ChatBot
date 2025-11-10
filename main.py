from utilities.utils import read_doc, write_markdown_as_pdf
from agent.graph_model import model

input_file_path = 'call_transcripts/30-10-2025.pdf'

if __name__ == '__main__':
    doc = read_doc(file_path = input_file_path)
    response = model.invoke({'transcript_document':doc})
    write_markdown_as_pdf(markdown_content = response.get('final_report').content)
    print('*'*100)
    print('FINISH')
    print('*'*100)