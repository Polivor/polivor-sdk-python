from enum import StrEnum

class AgentStatus(StrEnum):
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"
    DRAFT = "DRAFT"
    PENDING_ACCEPTANCE = "PENDING_ACCEPTANCE"
    PENDING_OWNERSHIP_APPROVAL = "PENDING_OWNERSHIP_APPROVAL"
    RETIRED = "RETIRED"
    SUSPENDED = "SUSPENDED"

    def __str__(self) -> str:
        return str(self.value)
