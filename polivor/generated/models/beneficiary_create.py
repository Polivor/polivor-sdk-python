from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.beneficiary_create_status import BeneficiaryCreateStatus
from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="BeneficiaryCreate")



@_attrs_define
class BeneficiaryCreate:
    """ 
        Attributes:
            external_id (str): The ID the agent sends in an authorize request; letters, digits and . _ : @ / -
            name (str):
            iban (str): Spaces and lowercase are accepted and normalised; the checksum is verified
            country (str):
            status (BeneficiaryCreateStatus | Unset):  Default: BeneficiaryCreateStatus.APPROVED.
            legal_entity_id (UUID | Unset): The legal entity whose list the beneficiary joins: each legal entity approves
                its own payees. Without it, the first legal entity of the tenant.
     """

    external_id: str
    name: str
    iban: str
    country: str
    status: BeneficiaryCreateStatus | Unset = BeneficiaryCreateStatus.APPROVED
    legal_entity_id: UUID | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        external_id = self.external_id

        name = self.name

        iban = self.iban

        country = self.country

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        legal_entity_id: str | Unset = UNSET
        if not isinstance(self.legal_entity_id, Unset):
            legal_entity_id = str(self.legal_entity_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "external_id": external_id,
            "name": name,
            "iban": iban,
            "country": country,
        })
        if status is not UNSET:
            field_dict["status"] = status
        if legal_entity_id is not UNSET:
            field_dict["legal_entity_id"] = legal_entity_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_id = d.pop("external_id")

        name = d.pop("name")

        iban = d.pop("iban")

        country = d.pop("country")

        _status = d.pop("status", UNSET)
        status: BeneficiaryCreateStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = BeneficiaryCreateStatus(_status)




        _legal_entity_id = d.pop("legal_entity_id", UNSET)
        legal_entity_id: UUID | Unset
        if isinstance(_legal_entity_id,  Unset):
            legal_entity_id = UNSET
        else:
            legal_entity_id = UUID(_legal_entity_id)




        beneficiary_create = cls(
            external_id=external_id,
            name=name,
            iban=iban,
            country=country,
            status=status,
            legal_entity_id=legal_entity_id,
        )

        return beneficiary_create

