from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mandate import Mandate
from ...models.problem import Problem
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    version: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/mandates/{id}/versions/{version}/revoke".format(id=quote(str(id), safe=""),version=quote(str(version), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Mandate | Problem | None:
    if response.status_code == 200:
        response_200 = Mandate.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Problem.from_dict(response.json())



        return response_409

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
    id: UUID,
    version: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Mandate | Problem]:
    """ Final and instant for that version; idempotent. Revoking the version in force leaves the agent with
    no authority until a new version is approved. Older versions are never reinstated.

    Args:
        id (UUID):
        version (str): major.minor, for example 2.1. A major version changes the rules, a minor
            version only the validity dates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Mandate | Problem]
     """


    kwargs = _get_kwargs(
        id=id,
version=version,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    version: str,
    *,
    client: AuthenticatedClient | Client,

) -> Mandate | Problem | None:
    """ Final and instant for that version; idempotent. Revoking the version in force leaves the agent with
    no authority until a new version is approved. Older versions are never reinstated.

    Args:
        id (UUID):
        version (str): major.minor, for example 2.1. A major version changes the rules, a minor
            version only the validity dates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Mandate | Problem
     """


    return sync_detailed(
        id=id,
version=version,
client=client,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    version: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Mandate | Problem]:
    """ Final and instant for that version; idempotent. Revoking the version in force leaves the agent with
    no authority until a new version is approved. Older versions are never reinstated.

    Args:
        id (UUID):
        version (str): major.minor, for example 2.1. A major version changes the rules, a minor
            version only the validity dates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Mandate | Problem]
     """


    kwargs = _get_kwargs(
        id=id,
version=version,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    version: str,
    *,
    client: AuthenticatedClient | Client,

) -> Mandate | Problem | None:
    """ Final and instant for that version; idempotent. Revoking the version in force leaves the agent with
    no authority until a new version is approved. Older versions are never reinstated.

    Args:
        id (UUID):
        version (str): major.minor, for example 2.1. A major version changes the rules, a minor
            version only the validity dates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Mandate | Problem
     """


    return (await asyncio_detailed(
        id=id,
version=version,
client=client,

    )).parsed
