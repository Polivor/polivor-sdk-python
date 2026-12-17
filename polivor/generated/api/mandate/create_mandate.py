from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mandate import Mandate
from ...models.mandate_body import MandateBody
from ...models.problem import Problem
from typing import cast



def _get_kwargs(
    *,
    body: MandateBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/mandates",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Mandate | Problem | None:
    if response.status_code == 201:
        response_201 = Mandate.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Problem.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Mandate | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MandateBody,

) -> Response[Mandate | Problem]:
    """ Create a native Financial Mandate (validated against financial-mandate/v0)

    Args:
        body (MandateBody): Native Financial Mandate body. The authoritative definition is
            docs/schema/financial-mandate.v0.json; validated against it on write. A DRAFT imported
            from AP2 holds only the mapped fields until a complete version is added.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Mandate | Problem]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: MandateBody,

) -> Mandate | Problem | None:
    """ Create a native Financial Mandate (validated against financial-mandate/v0)

    Args:
        body (MandateBody): Native Financial Mandate body. The authoritative definition is
            docs/schema/financial-mandate.v0.json; validated against it on write. A DRAFT imported
            from AP2 holds only the mapped fields until a complete version is added.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Mandate | Problem
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MandateBody,

) -> Response[Mandate | Problem]:
    """ Create a native Financial Mandate (validated against financial-mandate/v0)

    Args:
        body (MandateBody): Native Financial Mandate body. The authoritative definition is
            docs/schema/financial-mandate.v0.json; validated against it on write. A DRAFT imported
            from AP2 holds only the mapped fields until a complete version is added.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Mandate | Problem]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MandateBody,

) -> Mandate | Problem | None:
    """ Create a native Financial Mandate (validated against financial-mandate/v0)

    Args:
        body (MandateBody): Native Financial Mandate body. The authoritative definition is
            docs/schema/financial-mandate.v0.json; validated against it on write. A DRAFT imported
            from AP2 holds only the mapped fields until a complete version is added.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Mandate | Problem
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
