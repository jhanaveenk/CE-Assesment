from typing import TypedDict, Optional, List

class AgentState(TypedDict):
   user_query: str
   country: Optional[str]
   fields: Optional[List[str]]
   api_data: Optional[dict]
   answer: Optional[str]
   error: Optional[str]