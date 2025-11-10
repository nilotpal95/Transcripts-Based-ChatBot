import os
import yaml

from uuid import uuid4
from markdown_pdf import MarkdownPdf, Section

from langchain_openai import ChatOpenAI
from langchain_community.document_loaders import PDFMinerLoader

from types import NoneType
from typing_extensions import Dict, List
from langchain_core.runnables import Runnable
from langchain_core.documents import Document
from langchain.chat_models.base import BaseChatModel
from langchain_core.prompts.base import BasePromptTemplate
from langchain_core.output_parsers.base import BaseOutputParser


# Read Configuration File
def read_config(config_file_path:str) -> Dict:
    with open(config_file_path, 'rb') as config_file:
       config_data = yaml.safe_load(config_file)
    return config_data


# Document reader
def read_doc(file_path:str)->List[Document]:
    loader = PDFMinerLoader(file_path = file_path, mode = 'single')
    docs = loader.load()
    return docs

def write_markdown_as_pdf(markdown_content:str, output_directory:str = None)->None:
    if isinstance(output_directory, NoneType):
        output_directory = 'outputs'
         # Define CSS to make table borders visible
    # custom_css = '''
    # table {
    #     border-collapse: collapse;
    #     width: 200%;
    # }
    
    # }
    # th, td {
        
    # }
    # '''
    custom_css = '''table {
    border-collapse: collapse;
    border: 2px solid black;
    width: 100%;
    border-spacing: 0;
    }
    table, th, td {
    border: 1px solid black;
    }
    th, td {
    border: 1px solid black; 
    padding: 8px; 
    text-align: left;
    white-space: normal;
    word-wrap: break-word;
    overflow-wrap: break-word;
    }'''
    # Create a MarkdownPdf object
    pdf = MarkdownPdf()
    # Adding content to the pdf file
    pdf.add_section(Section(markdown_content), user_css = custom_css)
    # Writing the file
    os.makedirs(output_directory, exist_ok = True)
    file_name = f'{str(uuid4())}.pdf'
    output_file_path = os.path.join(output_directory,file_name)
    print(output_file_path)
    pdf.save(file_name = output_file_path)
    print('File saved successfully...')


# Model Initiation
def initialize_model(config:Dict) -> BaseChatModel:
    model = ChatOpenAI(model = config.get('model_name', 'gpt-4o-mini'),
                       temperature = config.get('model_temperature', 0.2),
                       top_p = config.get('model_top_p', 0.5),
                       max_retries = config.get('model_max_retries', 4),
                       seed = config.get('model_random_seed', 11))
    return model


# Initiate the chains
def get_chain(prompt:BasePromptTemplate, 
              model: BaseChatModel, 
              output_parser:BaseOutputParser = None) -> Runnable:
    if isinstance(output_parser, NoneType):
        return prompt | model
    else:
        return prompt | model | output_parser