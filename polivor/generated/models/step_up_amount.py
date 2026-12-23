from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="StepUpAmount")



@_attrs_define
class StepUpAmount:
    """ 
        Attributes:
            legal_entity_id (UUID):
            currency (str): The legal entity's base currency
            threshold_minor (int | None | Unset): Integer minor units in the base currency; null: off
     """

    legal_entity_id: UUID
    currency: str
    threshold_minor: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        legal_entity_id = str(self.legal_entity_id)

        currency = self.currency

        threshold_minor: int | None | Unset
        if isinstance(self.threshold_minor, Unset):
            threshold_minor = UNSET
        else:
            threshold_minor = self.threshold_minor


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "legal_entity_id": legal_entity_id,
            "currency": currency,
        })
        if threshold_minor is not UNSET:
            field_dict["threshold_minor"] = threshold_minor

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        legal_entity_id = UUID(d.pop("legal_entity_id"))




        currency = d.pop("currency")

        def _parse_threshold_minor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        threshold_minor = _parse_threshold_minor(d.pop("threshold_minor", UNSET))


        step_up_amount = cls(
            legal_entity_id=legal_entity_id,
            currency=currency,
            threshold_minor=threshold_minor,
        )


        step_up_amount.additional_properties = d
        return step_up_amount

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
