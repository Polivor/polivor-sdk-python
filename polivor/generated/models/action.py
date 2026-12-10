from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.action_payment_type import ActionPaymentType
from ..types import UNSET, Unset
from typing import cast
from typing import Literal, cast






T = TypeVar("T", bound="Action")



@_attrs_define
class Action:
    """ Unknown fields are ignored and never influence the decision.

        Attributes:
            type_ (Literal['PayInvoice']):
            amount_minor (int): Integer minor units (cents); never a float
            currency (str):
            debtor_account (str):
            payment_type (ActionPaymentType):
            beneficiary (Any): Unknown fields are ignored. Everything decisive about the beneficiary is computed by Polivor
                from the beneficiary list of the agent's legal entity and the account named, an IBAN or an account of another
                scheme.
            reference (str):
            fx_rate (str | Unset): For a payment in another currency than the legal entity's: the rate the agent expects to
                pay, as units of the payment currency for one unit of the base currency. It can only make the check stricter:
                the larger amount counts, and a rate far from the reference sends the payment to a person.
     """

    type_: Literal['PayInvoice']
    amount_minor: int
    currency: str
    debtor_account: str
    payment_type: ActionPaymentType
    beneficiary: Any
    reference: str
    fx_rate: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        amount_minor = self.amount_minor

        currency = self.currency

        debtor_account = self.debtor_account

        payment_type = self.payment_type.value

        beneficiary: Any
        beneficiary = self.beneficiary

        reference = self.reference

        fx_rate = self.fx_rate


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "amount_minor": amount_minor,
            "currency": currency,
            "debtor_account": debtor_account,
            "payment_type": payment_type,
            "beneficiary": beneficiary,
            "reference": reference,
        })
        if fx_rate is not UNSET:
            field_dict["fx_rate"] = fx_rate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal['PayInvoice'] , d.pop("type"))
        if type_ != 'PayInvoice':
            raise ValueError(f"type must match const 'PayInvoice', got '{type_}'")

        amount_minor = d.pop("amount_minor")

        currency = d.pop("currency")

        debtor_account = d.pop("debtor_account")

        payment_type = ActionPaymentType(d.pop("payment_type"))




        def _parse_beneficiary(data: object) -> Any:
            return cast(Any, data)

        beneficiary = _parse_beneficiary(d.pop("beneficiary"))


        reference = d.pop("reference")

        fx_rate = d.pop("fx_rate", UNSET)

        action = cls(
            type_=type_,
            amount_minor=amount_minor,
            currency=currency,
            debtor_account=debtor_account,
            payment_type=payment_type,
            beneficiary=beneficiary,
            reference=reference,
            fx_rate=fx_rate,
        )


        action.additional_properties = d
        return action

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
