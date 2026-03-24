from pydantic import BaseModel, Field
from typing import Optional




class WebSearchSchema(BaseModel):

    query: str = Field(description="The query to search the web for.")
    max_results: Optional[int] = Field(default=3, description="The maximum number of results to return.")



class ReadUrlSchema(BaseModel):

    url: str = Field(description="The URL to read the content from.")



class WriteReportSchema(BaseModel):

    filename: str = Field(description="The markdown filename to write the report to with extension .md.")
    content: str = Field(description="The markdown content to write to the report.")