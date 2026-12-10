from enum import StrEnum

class BeneficiaryStatus(StrEnum):
    APPROVED = "APPROVED"
    BLOCKED = "BLOCKED"
    PROPOSED = "PROPOSED"
    REJECTED = "REJECTED"

    def __str__(self) -> str:
        return str(self.value)
