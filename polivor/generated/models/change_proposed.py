from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import Literal, cast
from uuid import UUID






T = TypeVar("T", bound="ChangeProposed")



@_attrs_define
class ChangeProposed:
    """ 
        Attributes:
            change_request_id (UUID):
            status (Literal['PENDING']):
     """

    change_request_id: UUID
    status: Literal['PENDING']
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        change_request_id = str(self.change_request_id)

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "change_request_id": change_request_id,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        change_request_id = UUID(d.pop("change_request_id"))




        status = cast(Literal['PENDING'] , d.pop("status"))
        if status != 'PENDING':
            raise ValueError(f"status must match const 'PENDING', got '{status}'")

        change_proposed = cls(
            change_request_id=change_request_id,
            status=status,
        )


        change_proposed.additional_properties = d
        return change_proposed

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
