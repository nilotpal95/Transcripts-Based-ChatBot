from dotenv import load_dotenv

from utilities.utils import read_config, initialize_model, get_chain
from utilities.output_parsers import report_details_extractor_output_parser
from utilities.prompts import report_details_extractor_prompt, final_report_generator_prompt



load_dotenv()
config_file_path = 'config/config.yaml'

# Loading configurations
config = read_config(config_file_path = config_file_path)
# Initiating the Model
model = initialize_model(config = config)
# Initiating the Report Details Extractor chain
report_details_extractor_chain = get_chain(prompt = report_details_extractor_prompt, 
                                           model = model, 
                                           output_parser = report_details_extractor_output_parser)
# Initiating the Report Generator chain
final_report_generator_chain = get_chain(prompt = final_report_generator_prompt, 
                                         model = model)