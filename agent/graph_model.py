from langgraph.graph import StateGraph

from agent.schemas import AgentState
from agent.nodes import report_details_extractor_node, final_report_generator_node



# Instantiating the Graph
graph = StateGraph(state_schema = AgentState)
# Adding nodes
graph.add_node('report_details_extractor_node', report_details_extractor_node)
graph.add_node('final_report_generator_node', final_report_generator_node)
# Adding edges
graph.add_edge('report_details_extractor_node', 'final_report_generator_node')
# Set entry and exit points
graph.set_entry_point('report_details_extractor_node')
graph.set_finish_point('final_report_generator_node')

model = graph.compile()