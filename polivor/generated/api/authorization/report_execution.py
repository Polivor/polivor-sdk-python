from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.authorization_status import AuthorizationStatus
from ...models.execution_report import ExecutionReport
from ...models.problem import Problem
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    *,
    body: ExecutionReport,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/authorizations/{id}/execution".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AuthorizationStatus | Problem | None:
    if response.status_code == 200:
        response_200 = AuthorizationStatus.from_dict(response.json())



        return response_200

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

    if response.status_code == 410:
        response_410 = Problem.from_dict(response.json())



        return response_410

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AuthorizationStatus | Problem]:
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
    body: ExecutionReport,

) -> Response[AuthorizationStatus | Problem]:
    """ Enforcement point reports a terminal execution result (role enforcer)

     One terminal report per authorization. 409 ALREADY_REPORTED for a second one, 410
    REPORT_WINDOW_CLOSED more than 24 h after the authorization expired.
    REJECTED and FAILED release the reserved budget; EXECUTED keeps it consumed.

    Args:
        id (UUID):
        body (ExecutionReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthorizationStatus | Problem]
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
    body: ExecutionReport,

) -> AuthorizationStatus | Problem | None:
    """ Enforcement point reports a terminal execution result (role enforcer)

     One terminal report per authorization. 409 ALREADY_REPORTED for a second one, 410
    REPORT_WINDOW_CLOSED more than 24 h after the authorization expired.
    REJECTED and FAILED release the reserved budget; EXECUTED keeps it consumed.

    Args:
        id (UUID):
        body (ExecutionReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthorizationStatus | Problem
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
    body: ExecutionReport,

) -> Response[AuthorizationStatus | Problem]:
    """ Enforcement point reports a terminal execution result (role enforcer)

     One terminal report per authorization. 409 ALREADY_REPORTED for a second one, 410
    REPORT_WINDOW_CLOSED more than 24 h after the authorization expired.
    REJECTED and FAILED release the reserved budget; EXECUTED keeps it consumed.

    Args:
        id (UUID):
        body (ExecutionReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthorizationStatus | Problem]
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
    body: ExecutionReport,

) -> AuthorizationStatus | Problem | None:
    """ Enforcement point reports a terminal execution result (role enforcer)

     One terminal report per authorization. 409 ALREADY_REPORTED for a second one, 410
    REPORT_WINDOW_CLOSED more than 24 h after the authorization expired.
    REJECTED and FAILED release the reserved budget; EXECUTED keeps it consumed.

    Args:
        id (UUID):
        body (ExecutionReport):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthorizationStatus | Problem
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
