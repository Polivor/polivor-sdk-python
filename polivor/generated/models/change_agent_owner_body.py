from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="ChangeAgentOwnerBody")



@_attrs_define
class ChangeAgentOwnerBody:
    """ 
        Attributes:
            owner_person_id (UUID):
            suspend_now (bool | Unset): Production: suspend the agent until the new owner is approved, instead of the grace
                period
     """

    owner_person_id: UUID
    suspend_now: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        owner_person_id = str(self.owner_person_id)

        suspend_now = self.suspend_now


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "owner_person_id": owner_person_id,
        })
        if suspend_now is not UNSET:
            field_dict["suspend_now"] = suspend_now

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        owner_person_id = UUID(d.pop("owner_person_id"))




        suspend_now = d.pop("suspend_now", UNSET)

        change_agent_owner_body = cls(
            owner_person_id=owner_person_id,
            suspend_now=suspend_now,
        )

        return change_agent_owner_body

