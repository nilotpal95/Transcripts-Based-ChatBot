from typing_extensions import List
from pydantic import Field, BaseModel
from langchain_core.documents import Document
from utilities.schemas import ReportDetailsExtractorSchema


class AgentState(BaseModel):
    transcript_document: List[Document] = Field(..., description = 'The user provided transcript document.')
    report_details: ReportDetailsExtractorSchema = Field(default = None, description = 'Report details extracted by the report details extractor node')
    final_report: str = Field(default = None, description = 'Final report generated.')