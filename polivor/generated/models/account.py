from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.account_scheme import AccountScheme
from ..types import UNSET, Unset






T = TypeVar("T", bound="Account")



@_attrs_define
class Account:
    """ A bank account by scheme: IBAN (iban, bic optional), GB_SORT_CODE (sort_code, account_number), SWIFT_LOCAL (bic,
    account_number, bank_name, bank_address optional). Only the scheme's fields are read; the format and check digits
    are checked, not whether the account exists.

        Attributes:
            scheme (AccountScheme):
            iban (str | Unset):
            bic (str | Unset):
            sort_code (str | Unset):
            account_number (str | Unset):
            bank_name (str | Unset):
            bank_address (str | Unset):
     """

    scheme: AccountScheme
    iban: str | Unset = UNSET
    bic: str | Unset = UNSET
    sort_code: str | Unset = UNSET
    account_number: str | Unset = UNSET
    bank_name: str | Unset = UNSET
    bank_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        scheme = self.scheme.value

        iban = self.iban

        bic = self.bic

        sort_code = self.sort_code

        account_number = self.account_number

        bank_name = self.bank_name

        bank_address = self.bank_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "scheme": scheme,
        })
        if iban is not UNSET:
            field_dict["iban"] = iban
        if bic is not UNSET:
            field_dict["bic"] = bic
        if sort_code is not UNSET:
            field_dict["sort_code"] = sort_code
        if account_number is not UNSET:
            field_dict["account_number"] = account_number
        if bank_name is not UNSET:
            field_dict["bank_name"] = bank_name
        if bank_address is not UNSET:
            field_dict["bank_address"] = bank_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scheme = AccountScheme(d.pop("scheme"))




        iban = d.pop("iban", UNSET)

        bic = d.pop("bic", UNSET)

        sort_code = d.pop("sort_code", UNSET)

        account_number = d.pop("account_number", UNSET)

        bank_name = d.pop("bank_name", UNSET)

        bank_address = d.pop("bank_address", UNSET)

        account = cls(
            scheme=scheme,
            iban=iban,
            bic=bic,
            sort_code=sort_code,
            account_number=account_number,
            bank_name=bank_name,
            bank_address=bank_address,
        )


        account.additional_properties = d
        return account

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
