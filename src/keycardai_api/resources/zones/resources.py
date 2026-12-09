# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union, Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.zones import (
    resource_list_params,
    resource_create_params,
    resource_update_params,
    resource_retrieve_params,
)
from ..._base_client import make_request_options
from ...types.zones.metadata_param import MetadataParam
from ...types.zones.applications.resource import Resource
from ...types.zones.metadata_update_param import MetadataUpdateParam
from ...types.zones.resource_list_response import ResourceListResponse

__all__ = ["ResourcesResource", "AsyncResourcesResource"]


class ResourcesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ResourcesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/keycardai/keycard-python#accessing-raw-response-data-eg-headers
        """
        return ResourcesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ResourcesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/keycardai/keycard-python#with_streaming_response
        """
        return ResourcesResourceWithStreamingResponse(self)

    def create(
        self,
        zone_id: str,
        *,
        identifier: str,
        name: str,
        application_id: str | Omit = omit,
        application_type: Literal["native", "web"] | Omit = omit,
        credential_lifetime_seconds: int | Omit = omit,
        credential_placement: resource_create_params.CredentialPlacement | Omit = omit,
        credential_provider_id: str | Omit = omit,
        description: Optional[str] | Omit = omit,
        jwt_typ: Optional[Literal["at+jwt", "JWT"]] | Omit = omit,
        metadata: MetadataParam | Omit = omit,
        prefix: bool | Omit = omit,
        scopes: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Resource:
        """
        Creates a new Resource - a system that exposes protected information or
        functionality requiring authentication

        Args:
          identifier: User specified identifier, unique within the zone. Must not contain HTML tags
              (e.g. `<script>`, `<div>`) or control characters.

          name: Human-readable name. Must not contain HTML tags (e.g. `<script>`, `<div>`) or
              control characters.

          application_id: ID of the application that provides this resource

          application_type: The expected type of client for this credential. Native clients must use
              localhost URLs for redirect_uris or URIs with custom schemes. Web clients must
              use https URLs and must not use localhost as the hostname.

          credential_lifetime_seconds: Credential lifetime override in seconds. When set, overrides the default
              credential lifetime for this resource.

          credential_placement: How the resource's API takes a vault credential that cannot go out as `Bearer`
              or `Basic`. `type` is `keycard-api-key` for an API key or `keycard-password` for
              a username and password. Token exchange reads it only when the resource's
              credential provider has type `keycard-vault`. Without it, the credential
              provider or the vault secret's type decides the token type.

          credential_provider_id: ID of the credential provider to associate with the resource

          description: Human-readable description. Must not contain HTML tags (e.g. `<script>`,
              `<div>`) or control characters.

          jwt_typ: JWT header type for credentials minted by the zone issuer. Null uses the default
              (at+jwt).

          metadata: Entity metadata

          prefix: When true, the resource identifier is treated as a URI prefix and protects all
              URLs that share the identifier as a prefix. Defaults to false: resources only
              match by exact identifier unless explicitly enabled.

          scopes: Scopes supported by the resource

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._post(
            path_template("/zones/{zone_id}/resources", zone_id=zone_id),
            body=maybe_transform(
                {
                    "identifier": identifier,
                    "name": name,
                    "application_id": application_id,
                    "application_type": application_type,
                    "credential_lifetime_seconds": credential_lifetime_seconds,
                    "credential_placement": credential_placement,
                    "credential_provider_id": credential_provider_id,
                    "description": description,
                    "jwt_typ": jwt_typ,
                    "metadata": metadata,
                    "prefix": prefix,
                    "scopes": scopes,
                },
                resource_create_params.ResourceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Resource,
        )

    def retrieve(
        self,
        id: str,
        *,
        zone_id: str,
        expand: Union[Literal["credential_provider"], List[Literal["credential_provider"]]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Resource:
        """Returns details of a specific Resource by ID.

        Pass
        `expand[]=credential_provider` to include its credential provider.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/zones/{zone_id}/resources/{id}", zone_id=zone_id, id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"expand": expand}, resource_retrieve_params.ResourceRetrieveParams),
            ),
            cast_to=Resource,
        )

    def update(
        self,
        id: str,
        *,
        zone_id: str,
        application_id: Optional[str] | Omit = omit,
        application_type: Literal["native", "web"] | Omit = omit,
        credential_lifetime_seconds: Optional[int] | Omit = omit,
        credential_placement: Optional[resource_update_params.CredentialPlacement] | Omit = omit,
        credential_provider_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        identifier: str | Omit = omit,
        jwt_typ: Optional[Literal["at+jwt", "JWT"]] | Omit = omit,
        metadata: Optional[MetadataUpdateParam] | Omit = omit,
        name: str | Omit = omit,
        prefix: bool | Omit = omit,
        scopes: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Resource:
        """
        Updates a Resource's configuration and metadata

        Args:
          application_id: ID of the application that provides this resource (set to null to unset)

          application_type: The expected type of client for this credential. Native clients must use
              localhost URLs for redirect_uris or URIs with custom schemes. Web clients must
              use https URLs and must not use localhost as the hostname.

          credential_lifetime_seconds: Credential lifetime override in seconds. Set to null to clear the override and
              use the default.

          credential_placement: How the resource's API takes a vault credential that cannot go out as `Bearer`
              or `Basic`. `type` is `keycard-api-key` for an API key or `keycard-password` for
              a username and password. Token exchange reads it only when the resource's
              credential provider has type `keycard-vault`. Without it, the credential
              provider or the vault secret's type decides the token type.

          credential_provider_id: ID of the credential provider to associate with the resource (set to null to
              unset)

          description: Human-readable description. Must not contain HTML tags (e.g. `<script>`,
              `<div>`) or control characters.

          identifier: User specified identifier, unique within the zone. Must not contain HTML tags
              (e.g. `<script>`, `<div>`) or control characters.

          jwt_typ: JWT header type for credentials minted by the zone issuer. Null uses the default
              (at+jwt).

          metadata: Entity metadata (set to null or {} to remove metadata)

          name: Human-readable name. Must not contain HTML tags (e.g. `<script>`, `<div>`) or
              control characters.

          prefix: When true, the resource identifier is treated as a URI prefix, protecting all
              URLs that share the identifier as a prefix.

          scopes: Scopes supported by the resource (set to null to unset)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._patch(
            path_template("/zones/{zone_id}/resources/{id}", zone_id=zone_id, id=id),
            body=maybe_transform(
                {
                    "application_id": application_id,
                    "application_type": application_type,
                    "credential_lifetime_seconds": credential_lifetime_seconds,
                    "credential_placement": credential_placement,
                    "credential_provider_id": credential_provider_id,
                    "description": description,
                    "identifier": identifier,
                    "jwt_typ": jwt_typ,
                    "metadata": metadata,
                    "name": name,
                    "prefix": prefix,
                    "scopes": scopes,
                },
                resource_update_params.ResourceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Resource,
        )

    def list(
        self,
        zone_id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        credential_provider_id: str | Omit = omit,
        expand: Union[
            Literal["total_count", "credential_provider"], List[Literal["total_count", "credential_provider"]]
        ]
        | Omit = omit,
        filter_dependency_of_application_id_ne: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_id: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_identifier: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_owner_type: Literal["platform", "customer"] | Omit = omit,
        filter_slug: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_traits: Union[str, SequenceNotStr[str]] | Omit = omit,
        identifier: str | Omit = omit,
        limit: int | Omit = omit,
        query: Union[str, SequenceNotStr[str]] | Omit = omit,
        query_identifier: Union[str, SequenceNotStr[str]] | Omit = omit,
        query_name: Union[str, SequenceNotStr[str]] | Omit = omit,
        slug: str | Omit = omit,
        sort: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ResourceListResponse:
        """Returns a paginated list of resources in the specified zone.

        Use cursor
        pagination via `after`/`before`, and `expand[]=total_count` to include the
        matching row count. Pass `expand[]=credential_provider` to include each
        resource's credential provider. Filter by exact identifier via
        `filter[identifier]`. Filter by trait via `filter[traits]` (repeated params are
        OR'd) or `filter[traits][all]` (contains-all). The scalar `identifier` query
        parameter is a backward-compatible alias for `filter[identifier]`: exact match
        on a single value, folded into the same exact-match identifier filter.

        Args:
          after: Cursor for forward pagination

          before: Cursor for backward pagination

          credential_provider_id: Filter resources by credential provider ID

          filter_dependency_of_application_id_ne: Resources that are not a dependency of this application. Repeatable (none of),
              max 100.

          filter_id: Restrict results to resources with this publicId. Repeatable, max 100. Mutually
              exclusive with after/before.

          filter_identifier: Filter by exact resource identifier

          filter_owner_type: Filter by owner type: `platform` (Keycard-managed) or `customer` (org-created).

          filter_slug: Filter by exact resource slug

          filter_traits: Filter by trait. Repeated params are OR'd; each value is a single literal trait
              (a comma is a literal character). Use `filter[traits][all]` for contains-all.

          identifier: Backward-compatible alias for `filter[identifier]`: exact match on a single
              resource identifier.

          limit: Maximum number of items to return

          query: Search across name and identifier (substring match)

          query_identifier: Search by identifier (substring match)

          query_name: Search by name (substring match)

          sort: Comma-separated sort fields. Prefix with - for descending. Allowed: created_at,
              updated_at, name, identifier

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return self._get(
            path_template("/zones/{zone_id}/resources", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "credential_provider_id": credential_provider_id,
                        "expand": expand,
                        "filter_dependency_of_application_id_ne": filter_dependency_of_application_id_ne,
                        "filter_id": filter_id,
                        "filter_identifier": filter_identifier,
                        "filter_owner_type": filter_owner_type,
                        "filter_slug": filter_slug,
                        "filter_traits": filter_traits,
                        "identifier": identifier,
                        "limit": limit,
                        "query": query,
                        "query_identifier": query_identifier,
                        "query_name": query_name,
                        "slug": slug,
                        "sort": sort,
                    },
                    resource_list_params.ResourceListParams,
                ),
            ),
            cast_to=ResourceListResponse,
        )

    def delete(
        self,
        id: str,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Permanently deletes a Resource

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/zones/{zone_id}/resources/{id}", zone_id=zone_id, id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncResourcesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncResourcesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/keycardai/keycard-python#accessing-raw-response-data-eg-headers
        """
        return AsyncResourcesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncResourcesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/keycardai/keycard-python#with_streaming_response
        """
        return AsyncResourcesResourceWithStreamingResponse(self)

    async def create(
        self,
        zone_id: str,
        *,
        identifier: str,
        name: str,
        application_id: str | Omit = omit,
        application_type: Literal["native", "web"] | Omit = omit,
        credential_lifetime_seconds: int | Omit = omit,
        credential_placement: resource_create_params.CredentialPlacement | Omit = omit,
        credential_provider_id: str | Omit = omit,
        description: Optional[str] | Omit = omit,
        jwt_typ: Optional[Literal["at+jwt", "JWT"]] | Omit = omit,
        metadata: MetadataParam | Omit = omit,
        prefix: bool | Omit = omit,
        scopes: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Resource:
        """
        Creates a new Resource - a system that exposes protected information or
        functionality requiring authentication

        Args:
          identifier: User specified identifier, unique within the zone. Must not contain HTML tags
              (e.g. `<script>`, `<div>`) or control characters.

          name: Human-readable name. Must not contain HTML tags (e.g. `<script>`, `<div>`) or
              control characters.

          application_id: ID of the application that provides this resource

          application_type: The expected type of client for this credential. Native clients must use
              localhost URLs for redirect_uris or URIs with custom schemes. Web clients must
              use https URLs and must not use localhost as the hostname.

          credential_lifetime_seconds: Credential lifetime override in seconds. When set, overrides the default
              credential lifetime for this resource.

          credential_placement: How the resource's API takes a vault credential that cannot go out as `Bearer`
              or `Basic`. `type` is `keycard-api-key` for an API key or `keycard-password` for
              a username and password. Token exchange reads it only when the resource's
              credential provider has type `keycard-vault`. Without it, the credential
              provider or the vault secret's type decides the token type.

          credential_provider_id: ID of the credential provider to associate with the resource

          description: Human-readable description. Must not contain HTML tags (e.g. `<script>`,
              `<div>`) or control characters.

          jwt_typ: JWT header type for credentials minted by the zone issuer. Null uses the default
              (at+jwt).

          metadata: Entity metadata

          prefix: When true, the resource identifier is treated as a URI prefix and protects all
              URLs that share the identifier as a prefix. Defaults to false: resources only
              match by exact identifier unless explicitly enabled.

          scopes: Scopes supported by the resource

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._post(
            path_template("/zones/{zone_id}/resources", zone_id=zone_id),
            body=await async_maybe_transform(
                {
                    "identifier": identifier,
                    "name": name,
                    "application_id": application_id,
                    "application_type": application_type,
                    "credential_lifetime_seconds": credential_lifetime_seconds,
                    "credential_placement": credential_placement,
                    "credential_provider_id": credential_provider_id,
                    "description": description,
                    "jwt_typ": jwt_typ,
                    "metadata": metadata,
                    "prefix": prefix,
                    "scopes": scopes,
                },
                resource_create_params.ResourceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Resource,
        )

    async def retrieve(
        self,
        id: str,
        *,
        zone_id: str,
        expand: Union[Literal["credential_provider"], List[Literal["credential_provider"]]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Resource:
        """Returns details of a specific Resource by ID.

        Pass
        `expand[]=credential_provider` to include its credential provider.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/zones/{zone_id}/resources/{id}", zone_id=zone_id, id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"expand": expand}, resource_retrieve_params.ResourceRetrieveParams),
            ),
            cast_to=Resource,
        )

    async def update(
        self,
        id: str,
        *,
        zone_id: str,
        application_id: Optional[str] | Omit = omit,
        application_type: Literal["native", "web"] | Omit = omit,
        credential_lifetime_seconds: Optional[int] | Omit = omit,
        credential_placement: Optional[resource_update_params.CredentialPlacement] | Omit = omit,
        credential_provider_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        identifier: str | Omit = omit,
        jwt_typ: Optional[Literal["at+jwt", "JWT"]] | Omit = omit,
        metadata: Optional[MetadataUpdateParam] | Omit = omit,
        name: str | Omit = omit,
        prefix: bool | Omit = omit,
        scopes: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Resource:
        """
        Updates a Resource's configuration and metadata

        Args:
          application_id: ID of the application that provides this resource (set to null to unset)

          application_type: The expected type of client for this credential. Native clients must use
              localhost URLs for redirect_uris or URIs with custom schemes. Web clients must
              use https URLs and must not use localhost as the hostname.

          credential_lifetime_seconds: Credential lifetime override in seconds. Set to null to clear the override and
              use the default.

          credential_placement: How the resource's API takes a vault credential that cannot go out as `Bearer`
              or `Basic`. `type` is `keycard-api-key` for an API key or `keycard-password` for
              a username and password. Token exchange reads it only when the resource's
              credential provider has type `keycard-vault`. Without it, the credential
              provider or the vault secret's type decides the token type.

          credential_provider_id: ID of the credential provider to associate with the resource (set to null to
              unset)

          description: Human-readable description. Must not contain HTML tags (e.g. `<script>`,
              `<div>`) or control characters.

          identifier: User specified identifier, unique within the zone. Must not contain HTML tags
              (e.g. `<script>`, `<div>`) or control characters.

          jwt_typ: JWT header type for credentials minted by the zone issuer. Null uses the default
              (at+jwt).

          metadata: Entity metadata (set to null or {} to remove metadata)

          name: Human-readable name. Must not contain HTML tags (e.g. `<script>`, `<div>`) or
              control characters.

          prefix: When true, the resource identifier is treated as a URI prefix, protecting all
              URLs that share the identifier as a prefix.

          scopes: Scopes supported by the resource (set to null to unset)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._patch(
            path_template("/zones/{zone_id}/resources/{id}", zone_id=zone_id, id=id),
            body=await async_maybe_transform(
                {
                    "application_id": application_id,
                    "application_type": application_type,
                    "credential_lifetime_seconds": credential_lifetime_seconds,
                    "credential_placement": credential_placement,
                    "credential_provider_id": credential_provider_id,
                    "description": description,
                    "identifier": identifier,
                    "jwt_typ": jwt_typ,
                    "metadata": metadata,
                    "name": name,
                    "prefix": prefix,
                    "scopes": scopes,
                },
                resource_update_params.ResourceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Resource,
        )

    async def list(
        self,
        zone_id: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        credential_provider_id: str | Omit = omit,
        expand: Union[
            Literal["total_count", "credential_provider"], List[Literal["total_count", "credential_provider"]]
        ]
        | Omit = omit,
        filter_dependency_of_application_id_ne: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_id: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_identifier: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_owner_type: Literal["platform", "customer"] | Omit = omit,
        filter_slug: Union[str, SequenceNotStr[str]] | Omit = omit,
        filter_traits: Union[str, SequenceNotStr[str]] | Omit = omit,
        identifier: str | Omit = omit,
        limit: int | Omit = omit,
        query: Union[str, SequenceNotStr[str]] | Omit = omit,
        query_identifier: Union[str, SequenceNotStr[str]] | Omit = omit,
        query_name: Union[str, SequenceNotStr[str]] | Omit = omit,
        slug: str | Omit = omit,
        sort: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ResourceListResponse:
        """Returns a paginated list of resources in the specified zone.

        Use cursor
        pagination via `after`/`before`, and `expand[]=total_count` to include the
        matching row count. Pass `expand[]=credential_provider` to include each
        resource's credential provider. Filter by exact identifier via
        `filter[identifier]`. Filter by trait via `filter[traits]` (repeated params are
        OR'd) or `filter[traits][all]` (contains-all). The scalar `identifier` query
        parameter is a backward-compatible alias for `filter[identifier]`: exact match
        on a single value, folded into the same exact-match identifier filter.

        Args:
          after: Cursor for forward pagination

          before: Cursor for backward pagination

          credential_provider_id: Filter resources by credential provider ID

          filter_dependency_of_application_id_ne: Resources that are not a dependency of this application. Repeatable (none of),
              max 100.

          filter_id: Restrict results to resources with this publicId. Repeatable, max 100. Mutually
              exclusive with after/before.

          filter_identifier: Filter by exact resource identifier

          filter_owner_type: Filter by owner type: `platform` (Keycard-managed) or `customer` (org-created).

          filter_slug: Filter by exact resource slug

          filter_traits: Filter by trait. Repeated params are OR'd; each value is a single literal trait
              (a comma is a literal character). Use `filter[traits][all]` for contains-all.

          identifier: Backward-compatible alias for `filter[identifier]`: exact match on a single
              resource identifier.

          limit: Maximum number of items to return

          query: Search across name and identifier (substring match)

          query_identifier: Search by identifier (substring match)

          query_name: Search by name (substring match)

          sort: Comma-separated sort fields. Prefix with - for descending. Allowed: created_at,
              updated_at, name, identifier

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        return await self._get(
            path_template("/zones/{zone_id}/resources", zone_id=zone_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "credential_provider_id": credential_provider_id,
                        "expand": expand,
                        "filter_dependency_of_application_id_ne": filter_dependency_of_application_id_ne,
                        "filter_id": filter_id,
                        "filter_identifier": filter_identifier,
                        "filter_owner_type": filter_owner_type,
                        "filter_slug": filter_slug,
                        "filter_traits": filter_traits,
                        "identifier": identifier,
                        "limit": limit,
                        "query": query,
                        "query_identifier": query_identifier,
                        "query_name": query_name,
                        "slug": slug,
                        "sort": sort,
                    },
                    resource_list_params.ResourceListParams,
                ),
            ),
            cast_to=ResourceListResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        zone_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Permanently deletes a Resource

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not zone_id:
            raise ValueError(f"Expected a non-empty value for `zone_id` but received {zone_id!r}")
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/zones/{zone_id}/resources/{id}", zone_id=zone_id, id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class ResourcesResourceWithRawResponse:
    def __init__(self, resources: ResourcesResource) -> None:
        self._resources = resources

        self.create = to_raw_response_wrapper(
            resources.create,
        )
        self.retrieve = to_raw_response_wrapper(
            resources.retrieve,
        )
        self.update = to_raw_response_wrapper(
            resources.update,
        )
        self.list = to_raw_response_wrapper(
            resources.list,
        )
        self.delete = to_raw_response_wrapper(
            resources.delete,
        )


class AsyncResourcesResourceWithRawResponse:
    def __init__(self, resources: AsyncResourcesResource) -> None:
        self._resources = resources

        self.create = async_to_raw_response_wrapper(
            resources.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            resources.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            resources.update,
        )
        self.list = async_to_raw_response_wrapper(
            resources.list,
        )
        self.delete = async_to_raw_response_wrapper(
            resources.delete,
        )


class ResourcesResourceWithStreamingResponse:
    def __init__(self, resources: ResourcesResource) -> None:
        self._resources = resources

        self.create = to_streamed_response_wrapper(
            resources.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            resources.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            resources.update,
        )
        self.list = to_streamed_response_wrapper(
            resources.list,
        )
        self.delete = to_streamed_response_wrapper(
            resources.delete,
        )


class AsyncResourcesResourceWithStreamingResponse:
    def __init__(self, resources: AsyncResourcesResource) -> None:
        self._resources = resources

        self.create = async_to_streamed_response_wrapper(
            resources.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            resources.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            resources.update,
        )
        self.list = async_to_streamed_response_wrapper(
            resources.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            resources.delete,
        )
