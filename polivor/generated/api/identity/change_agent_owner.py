from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.agent import Agent
from ...models.change_agent_owner_body import ChangeAgentOwnerBody
from ...models.ownership_requested import OwnershipRequested
from ...models.problem import Problem
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: ChangeAgentOwnerBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/agents/{id}/owner".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Agent | OwnershipRequested | Problem | None:
    if response.status_code == 200:
        response_200 = Agent.from_dict(response.json())



        return response_200

    if response.status_code == 202:
        response_202 = OwnershipRequested.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Agent | OwnershipRequested | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeAgentOwnerBody,

) -> Response[Agent | OwnershipRequested | Problem]:
    """ Hands the agent to another person. In a sandbox at once. In production the new owner, an active
    user, accepts and a holder of Approve ownership approves (202); the current owner stays accountable
    until then. The agent keeps running for a 7-day grace period, or stops at once with suspend_now. A
    draft agent is submitted again to the person named.

    Args:
        id (UUID):
        body (ChangeAgentOwnerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | OwnershipRequested | Problem]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeAgentOwnerBody,

) -> Agent | OwnershipRequested | Problem | None:
    """ Hands the agent to another person. In a sandbox at once. In production the new owner, an active
    user, accepts and a holder of Approve ownership approves (202); the current owner stays accountable
    until then. The agent keeps running for a 7-day grace period, or stops at once with suspend_now. A
    draft agent is submitted again to the person named.

    Args:
        id (UUID):
        body (ChangeAgentOwnerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | OwnershipRequested | Problem
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeAgentOwnerBody,

) -> Response[Agent | OwnershipRequested | Problem]:
    """ Hands the agent to another person. In a sandbox at once. In production the new owner, an active
    user, accepts and a holder of Approve ownership approves (202); the current owner stays accountable
    until then. The agent keeps running for a 7-day grace period, or stops at once with suspend_now. A
    draft agent is submitted again to the person named.

    Args:
        id (UUID):
        body (ChangeAgentOwnerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Agent | OwnershipRequested | Problem]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeAgentOwnerBody,

) -> Agent | OwnershipRequested | Problem | None:
    """ Hands the agent to another person. In a sandbox at once. In production the new owner, an active
    user, accepts and a holder of Approve ownership approves (202); the current owner stays accountable
    until then. The agent keeps running for a 7-day grace period, or stops at once with suspend_now. A
    draft agent is submitted again to the person named.

    Args:
        id (UUID):
        body (ChangeAgentOwnerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Agent | OwnershipRequested | Problem
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
