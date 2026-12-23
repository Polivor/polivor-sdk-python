from enum import StrEnum

class OwnershipRequestedStatus(StrEnum):
    PENDING_ACCEPTANCE = "PENDING_ACCEPTANCE"
    PENDING_OWNERSHIP_APPROVAL = "PENDING_OWNERSHIP_APPROVAL"

    def __str__(self) -> str:
        return str(self.value)
