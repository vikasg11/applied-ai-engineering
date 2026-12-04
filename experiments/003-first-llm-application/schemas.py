
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Finding(BaseModel):
    model_config = ConfigDict(extra="forbid")

    severity: Literal["HIGH", "MEDIUM", "LOW"]

    category: Literal[
        "SECURITY",
        "CORRECTNESS",
        "RESOURCE_MANAGEMENT",
        "MAINTAINABILITY",
        "OTHER",
    ]

    file: str = Field(min_length=1)

    description: str = Field(
        min_length=1,
        max_length=500,
    )

    evidence: str = Field(
        min_length=1,
        max_length=500,
    )

    recommendation: str = Field(
        min_length=1,
        max_length=500,
    )


class ReviewResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    summary: str = Field(
        min_length=1,
        max_length=500,
    )

    findings: list[Finding] = Field(
        max_length=10,
    )
