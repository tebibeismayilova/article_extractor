from pydantic import BaseModel
from typing import Optional

class AnalyzeRequest(BaseModel):
    url: Optional[str] = None
    text: Optional[str] = None

class Fact(BaseModel):
    claim: str
    subject: str
    confidence: str

class AnalysisResult(BaseModel):
    title: str
    source_type: str
    word_count: int
    facts: list[Fact]
    key_entities: list[str]
    main_topic: str
