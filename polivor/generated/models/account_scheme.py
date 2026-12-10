from enum import StrEnum

class AccountScheme(StrEnum):
    GB_SORT_CODE = "GB_SORT_CODE"
    IBAN = "IBAN"
    SWIFT_LOCAL = "SWIFT_LOCAL"

    def __str__(self) -> str:
        return str(self.value)
