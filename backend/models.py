from pydantic import BaseModel, Field
from typing import Literal


class IncidentCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1, max_length=2000)

    category: Literal[
        "Phishing",
        "Malware",
        "Unauthorized Access",
        "Data Breach",
        "Other"
    ]

    severity: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ]


class IncidentUpdate(BaseModel):
    status: Literal[
        "Open",
        "Investigating",
        "Resolved"
    ]
