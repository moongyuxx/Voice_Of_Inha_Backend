from pydantic import BaseModel, Field
from typing import List
from datetime import date

class CallCreate(BaseModel):
    phone: str
    callDate: date ##str도 가능(프론트와 협의)
    totalSeconds: int = Field(ge=0)
    riskScore: int = Field(ge=0, le=100)
    fraudType: str
    keywords: List[str]
    audioUrl: str

class CallResponse(BaseModel):
    id: int
    callDate: date
    totalSeconds: int
    riskScore: int
    fraudType: str
    keywords: list[str]
    audioUrl: str

    class Config:
        from_attributes = True

# 목록 응답 래퍼
class CallList(BaseModel):
    total: int
    items: List[CallResponse]