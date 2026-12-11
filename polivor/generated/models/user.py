from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.tenant_role import TenantRole
from ..models.user_status import UserStatus
from uuid import UUID






T = TypeVar("T", bound="User")



@_attrs_define
class User:
    """ 
        Attributes:
            id (UUID):
            person_id (UUID):
            role (TenantRole): A user's role in the tenant: VIEWER reads; APPROVER also approves mandate versions; ADMIN
                does everything. Named once so generated clients get one type for it.
            status (UserStatus):
     """

    id: UUID
    person_id: UUID
    role: TenantRole
    status: UserStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        person_id = str(self.person_id)

        role = self.role.value

        status = self.status.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "person_id": person_id,
            "role": role,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        person_id = UUID(d.pop("person_id"))




        role = TenantRole(d.pop("role"))




        status = UserStatus(d.pop("status"))




        user = cls(
            id=id,
            person_id=person_id,
            role=role,
            status=status,
        )


        user.additional_properties = d
        return user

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
