from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.evidence_row import EvidenceRow
from ...models.problem import Problem
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    from_seq: int | Unset = UNSET,
    limit: int | Unset = 100,
    chain_id: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["from_seq"] = from_seq

    params["limit"] = limit

    json_chain_id: str | Unset = UNSET
    if not isinstance(chain_id, Unset):
        json_chain_id = str(chain_id)
    params["chain_id"] = json_chain_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/evidence",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Problem | list[EvidenceRow] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = EvidenceRow.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = Problem.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())



        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Problem | list[EvidenceRow]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_seq: int | Unset = UNSET,
    limit: int | Unset = 100,
    chain_id: UUID | Unset = UNSET,

) -> Response[Problem | list[EvidenceRow]]:
    """ 
    Args:
        from_seq (int | Unset):
        limit (int | Unset):  Default: 100.
        chain_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | list[EvidenceRow]]
     """


    kwargs = _get_kwargs(
        from_seq=from_seq,
limit=limit,
chain_id=chain_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    from_seq: int | Unset = UNSET,
    limit: int | Unset = 100,
    chain_id: UUID | Unset = UNSET,

) -> Problem | list[EvidenceRow] | None:
    """ 
    Args:
        from_seq (int | Unset):
        limit (int | Unset):  Default: 100.
        chain_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | list[EvidenceRow]
     """


    return sync_detailed(
        client=client,
from_seq=from_seq,
limit=limit,
chain_id=chain_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_seq: int | Unset = UNSET,
    limit: int | Unset = 100,
    chain_id: UUID | Unset = UNSET,

) -> Response[Problem | list[EvidenceRow]]:
    """ 
    Args:
        from_seq (int | Unset):
        limit (int | Unset):  Default: 100.
        chain_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | list[EvidenceRow]]
     """


    kwargs = _get_kwargs(
        from_seq=from_seq,
limit=limit,
chain_id=chain_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_seq: int | Unset = UNSET,
    limit: int | Unset = 100,
    chain_id: UUID | Unset = UNSET,

) -> Problem | list[EvidenceRow] | None:
    """ 
    Args:
        from_seq (int | Unset):
        limit (int | Unset):  Default: 100.
        chain_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | list[EvidenceRow]
     """


    return (await asyncio_detailed(
        client=client,
from_seq=from_seq,
limit=limit,
chain_id=chain_id,

    )).parsed
