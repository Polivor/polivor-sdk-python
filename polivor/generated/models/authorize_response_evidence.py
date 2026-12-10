from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="AuthorizeResponseEvidence")



@_attrs_define
class AuthorizeResponseEvidence:
    """ 
        Attributes:
            id (UUID):
            seq (int): The row's place in its chain
            chain_id (UUID | Unset):
     """

    id: UUID
    seq: int
    chain_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        seq = self.seq

        chain_id: str | Unset = UNSET
        if not isinstance(self.chain_id, Unset):
            chain_id = str(self.chain_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "seq": seq,
        })
        if chain_id is not UNSET:
            field_dict["chain_id"] = chain_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        seq = d.pop("seq")

        _chain_id = d.pop("chain_id", UNSET)
        chain_id: UUID | Unset
        if isinstance(_chain_id,  Unset):
            chain_id = UNSET
        else:
            chain_id = UUID(_chain_id)




        authorize_response_evidence = cls(
            id=id,
            seq=seq,
            chain_id=chain_id,
        )


        authorize_response_evidence.additional_properties = d
        return authorize_response_evidence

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
