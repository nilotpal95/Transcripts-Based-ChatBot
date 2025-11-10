from agent.schemas import AgentState
from utilities.artefacts import report_details_extractor_chain, final_report_generator_chain

def report_details_extractor_node(state:AgentState):
    print('report_details_extractor_node started...')
    transcript_document = state.transcript_document
    report_details = report_details_extractor_chain.invoke({'transcript_document':transcript_document})
    print('report_details_extractor_node finished...')
    return {'report_details':report_details}

def final_report_generator_node(state:AgentState):
    print('final_report_generator_node started...')
    report_details = state.report_details
    final_report = final_report_generator_chain.invoke({'report_details':report_details})
    print('final_report_generator_node finished...')
    return {'final_report':final_report}