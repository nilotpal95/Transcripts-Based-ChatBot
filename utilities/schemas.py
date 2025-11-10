from pydantic import BaseModel, Field
from typing_extensions import List, Dict, Union, Any


class PlanOfActionSchema(BaseModel):
    task: str = Field(..., description = 'Task that needs to be completed')
    assignee: str = Field(..., description = 'Name of the assignee')
    assigned_to : str = Field(..., description = 'Name of the person the task has been assigned to if there is any explicit mentioning')
    due_date: str = Field(..., description = 'Deadline for the task if applicable')


class ReportDetailsExtractorSchema(BaseModel):
    members: List[str] = Field(..., description = 'List of names of the people present in the call')
    contribution: Dict[str,Union[List[str],str,Any]] = Field(..., description = 'Mapping of the list of topics that each member talked about. The key is the name of the member, the value is a list of all the topics that they contributed in.')
    agenda: str = Field(..., description = 'Detailed agenda of the call')
    crux: str = Field(..., description = 'CRUX of the call')
    summary: str = Field(..., description = 'Detailed summary of the call')
    plan_of_action: List[PlanOfActionSchema] = Field(..., description = 'Detailed, Sequential and well Structured step by step plan of action to be followed. To be derived from the call.')