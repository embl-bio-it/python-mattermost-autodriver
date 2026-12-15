from ._base import Base, FileType
from typing import Any

__all__ = ["Properties"]


class Properties(Base):

    def create_property_field(
        self,
        group_name: str,
        object_type: str,
        name: str,
        type: str,
        target_type: str,
        attrs: dict[str, Any] | None = None,
        target_id: str | None = None,
        permission_field: str | None = None,
        permission_values: str | None = None,
        permission_options: str | None = None,
        linked_field_id: str | None = None,
    ):
        """Create a property field

        group_name: The name of the property group
        object_type: The type of object this property field applies to
        name: The name of the property field
        type: The type of property field. ``rank`` is a select whose options are ordered by the ``rank`` each option carries. ``graph`` is a hierarchical multiselect: its options can sit below other options.

        attrs: Additional attributes for the property field
        target_type: The scope level of the property
        target_id: The ID of the target
        permission_field: Permission level for editing (and deleting) the field definition. ``creator`` grants the user recorded in the field's ``created_by``, in addition to everyone ``admin`` grants. It is only valid on fields whose object type is ``post`` or ``channel``; any other object type is rejected with 400. Only system admins can set this; ignored for non-admin users. Default: ``'member'`` (applied server-side when omitted)
        permission_values: Permission level for setting values on objects. ``creator`` grants the creator of the object the value is attached to — the post's author for ``post`` fields, the channel's creator for ``channel`` fields — in addition to everyone ``admin`` grants. It is only valid on fields whose object type is ``post`` or ``channel``; any other object type is rejected with 400. Only system admins can set this; ignored for non-admin users. Default: ``'member'`` (applied server-side when omitted)
        permission_options: Permission level for managing options on select/multiselect fields. ``creator`` grants the user recorded in the field's ``created_by``, in addition to everyone ``admin`` grants. It is only valid on fields whose object type is ``post`` or ``channel``; any other object type is rejected with 400. Only system admins can set this; ignored for non-admin users. Default: ``'member'`` (applied server-side when omitted)
        linked_field_id: The ID of a template field to link to. The source must be a template field in the same group, must not itself be linked, and must not be deleted. When set, the created field inherits the source's type, options, and security attributes; the ``type`` field in the request body is ignored. Can only be set at creation time. To unlink the field later, patch ``linked_field_id`` to an empty string.


        `Read in Mattermost API docs (properties - CreatePropertyField) <https://developers.mattermost.com/api-documentation/#/operations/CreatePropertyField>`_

        """
        __options = {
            "name": name,
            "type": type,
            "attrs": attrs,
            "target_type": target_type,
            "target_id": target_id,
            "permission_field": permission_field,
            "permission_values": permission_values,
            "permission_options": permission_options,
            "linked_field_id": linked_field_id,
        }
        return self.client.post(f"/api/v4/properties/groups/{group_name}/{object_type}/fields", options=__options)

    def get_property_fields(
        self,
        group_name: str,
        object_type: str,
        channel_id: str | None = None,
        team_id: str | None = None,
        target_type: str | None = None,
        target_id: str | None = None,
        since: int | None = None,
        cursor_id: str | None = None,
        cursor_create_at: int | None = None,
        cursor_update_at: int | None = None,
        per_page: int | None = None,
    ):
        """Get property fields

        group_name: The name of the property group
        object_type: The type of object to retrieve property fields for
        channel_id: Hierarchical scope. When set, the response includes system-level rows, team-level rows for the channel's team, and channel-level rows for this channel. Mutually exclusive with ``target_type`` and ``target_id``. Requires ``read_channel`` on the channel.

        team_id: Hierarchical scope. When set without ``channel_id``, the response includes system-level and team-level rows for this team. When ``channel_id`` is also set, this value is ignored — the channel's team is resolved server-side and used instead. Mutually exclusive with ``target_type`` and ``target_id``. Requires ``view_team`` on the team.

        target_type: Single-target scope. One of ``system``, ``team``, or ``channel``. Required in single-target mode. Mutually exclusive with ``channel_id`` and ``team_id``.

        target_id: Single-target scope. Required when ``target_type`` is ``channel`` or ``team``. Mutually exclusive with ``channel_id`` and ``team_id``.

        since: Unix timestamp in milliseconds. When greater than 0, returns fields with ``update_at`` greater than or equal to this value, including tombstones.

        cursor_id: The ID of the last property field from the previous page, for cursor-based pagination.
        cursor_create_at: The ``create_at`` timestamp of the last property field from the previous page. Required alongside ``cursor_id`` when ``since`` is absent. Mutually exclusive with ``cursor_update_at``.

        cursor_update_at: The ``update_at`` timestamp of the last property field from the previous page. Required alongside ``cursor_id`` when ``since`` is present. Mutually exclusive with ``cursor_create_at``.

        per_page: The number of property fields per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (properties - GetPropertyFields) <https://developers.mattermost.com/api-documentation/#/operations/GetPropertyFields>`_

        """
        __params = {
            "channel_id": channel_id,
            "team_id": team_id,
            "target_type": target_type,
            "target_id": target_id,
            "since": since,
            "cursor_id": cursor_id,
            "cursor_create_at": cursor_create_at,
            "cursor_update_at": cursor_update_at,
            "per_page": per_page,
        }
        return self.client.get(f"/api/v4/properties/groups/{group_name}/{object_type}/fields", params=__params)

    def get_channel_attribute_compliance_summary_for_new_field(self, group_name: str, object_type: str):
        """Summarize channels missing a value for a new channel attribute

        group_name: The name of the property group. Only ``access_control`` is supported.
        object_type: The type of object the property field applies to. Only ``channel`` is supported.

        `Read in Mattermost API docs (properties - GetChannelAttributeComplianceSummaryForNewField) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelAttributeComplianceSummaryForNewField>`_

        """
        return self.client.get(f"/api/v4/properties/groups/{group_name}/{object_type}/fields/missing_values/summary")

    def search_property_fields(
        self,
        group_name: str,
        object_types: list[str],
        channel_id: str | None = None,
        team_id: str | None = None,
        target_type: str | None = None,
        target_id: str | None = None,
        since: int | None = None,
        cursor_id: str | None = None,
        cursor_create_at: int | None = None,
        cursor_update_at: int | None = None,
        per_page: int | None = None,
    ):
        """Search property fields across multiple object types

        group_name: The name of the property group
        object_types: One or more object types to include in the response. At least one value is required; unknown values return 400.

        channel_id: Hierarchical scope. When set, the response includes system-level rows, team-level rows for the channel's team, and channel-level rows for this channel across every requested ``object_types``. Mutually exclusive with ``target_type``/``target_id``. Requires ``read_channel`` on the channel.

        team_id: Hierarchical scope. When set without ``channel_id``, the response includes system-level and team-level rows for this team across every requested ``object_types``. When ``channel_id`` is also set, this value is ignored — the channel's team is resolved server-side and used instead. Mutually exclusive with ``target_type``/``target_id``. Requires ``view_team`` on the team.

        target_type: Single-target scope. Mutually exclusive with ``channel_id`` and ``team_id``. Required if no hierarchical scope is given, except when ``object_types`` is exactly ``["system"]`` — in that case any scope or target params are ignored and the endpoint resolves to ``target_type=system``.

        target_id: Single-target scope. Required when ``target_type`` is ``channel`` or ``team``. Mutually exclusive with ``channel_id`` and ``team_id``.

        since: Unix timestamp in milliseconds. When greater than 0, returns fields with ``update_at`` greater than or equal to this value, including tombstones.

        cursor_id: The ID of the last property field from the previous page, for cursor-based pagination.
        cursor_create_at: The ``create_at`` timestamp of the last property field from the previous page. Required alongside ``cursor_id`` when ``since`` is absent. Mutually exclusive with ``cursor_update_at``.

        cursor_update_at: The ``update_at`` timestamp of the last property field from the previous page. Required alongside ``cursor_id`` when ``since`` is present. Mutually exclusive with ``cursor_create_at``.

        per_page: The number of property fields per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (properties - SearchPropertyFields) <https://developers.mattermost.com/api-documentation/#/operations/SearchPropertyFields>`_

        """
        __options = {
            "object_types": object_types,
            "channel_id": channel_id,
            "team_id": team_id,
            "target_type": target_type,
            "target_id": target_id,
            "since": since,
            "cursor_id": cursor_id,
            "cursor_create_at": cursor_create_at,
            "cursor_update_at": cursor_update_at,
            "per_page": per_page,
        }
        return self.client.post(f"/api/v4/properties/groups/{group_name}/fields/search", options=__options)

    def search_global_attributes(
        self, term: str | None = None, source: str | None = None, resource_type: str | None = None
    ):
        """Search the Global Attributes listing

        term: Case-insensitive substring matched against the display name and the field name.

        source: Keep only rows from this source. ``plugin`` matches a field created by a plugin or owned by one; ``ldap``, ``saml``, and ``openid`` match a field synced from that identity source; ``managed`` matches a field with no plugin, sync source, or owner. Omit for every source.

        resource_type: Keep only rows applying to this resource type: a template with a live linked field of that type, or an unlinked field of that type. A type this server does not offer (channel attributes need the ChannelAttributes feature flag and an Enterprise Advanced licence, post attributes the PostAttributes feature flag and an Enterprise Advanced licence) lists nothing. Omit for every resource type.


        `Read in Mattermost API docs (properties - SearchGlobalAttributes) <https://developers.mattermost.com/api-documentation/#/operations/SearchGlobalAttributes>`_

        """
        __options = {"term": term, "source": source, "resource_type": resource_type}
        return self.client.post("""/api/v4/properties/groups/access_control/attributes/search""", options=__options)

    def update_property_field(self, group_name: str, object_type: str, field_id: str, options: Any):
        """Update a property field

        group_name: The name of the property group
        object_type: The type of object this property field applies to
        field_id: Property field ID

        `Read in Mattermost API docs (properties - UpdatePropertyField) <https://developers.mattermost.com/api-documentation/#/operations/UpdatePropertyField>`_

        """
        return self.client.patch(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}", options=options
        )

    def delete_property_field(self, group_name: str, object_type: str, field_id: str):
        """Delete a property field

        group_name: The name of the property group
        object_type: The type of object this property field applies to
        field_id: Property field ID

        `Read in Mattermost API docs (properties - DeletePropertyField) <https://developers.mattermost.com/api-documentation/#/operations/DeletePropertyField>`_

        """
        return self.client.delete(f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}")

    def get_property_field_options(
        self,
        group_name: str,
        object_type: str,
        field_id: str,
        cursor_id: str | None = None,
        cursor_create_at: int | None = None,
        per_page: int | None = None,
    ):
        """Get property field options

        group_name: The name of the property group
        object_type: The object type of the property field
        field_id: Property field ID
        cursor_id: The ``next_cursor_id`` from the previous page. Send it together with ``cursor_create_at``, or send neither.

        cursor_create_at: The ``next_cursor_create_at`` from the previous page. Send it together with ``cursor_id``, or send neither.

        per_page: The number of options per page. The maximum is 200. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (properties - GetPropertyFieldOptions) <https://developers.mattermost.com/api-documentation/#/operations/GetPropertyFieldOptions>`_

        """
        __params = {"cursor_id": cursor_id, "cursor_create_at": cursor_create_at, "per_page": per_page}
        return self.client.get(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}/options", params=__params
        )

    def create_property_field_options(self, group_name: str, object_type: str, field_id: str, options: list[Any]):
        """Create property field options

        group_name: The name of the property group
        object_type: The object type of the property field
        field_id: Property field ID

        `Read in Mattermost API docs (properties - CreatePropertyFieldOptions) <https://developers.mattermost.com/api-documentation/#/operations/CreatePropertyFieldOptions>`_

        """
        return self.client.post(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}/options", options=options
        )

    def update_property_field_options(self, group_name: str, object_type: str, field_id: str, options: list[Any]):
        """Update property field options

        group_name: The name of the property group
        object_type: The object type of the property field
        field_id: Property field ID

        `Read in Mattermost API docs (properties - UpdatePropertyFieldOptions) <https://developers.mattermost.com/api-documentation/#/operations/UpdatePropertyFieldOptions>`_

        """
        return self.client.patch(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}/options", options=options
        )

    def delete_property_field_options(self, group_name: str, object_type: str, field_id: str, params: list[str]):
        """Delete property field options

        group_name: The name of the property group
        object_type: The object type of the property field
        field_id: Property field ID

        `Read in Mattermost API docs (properties - DeletePropertyFieldOptions) <https://developers.mattermost.com/api-documentation/#/operations/DeletePropertyFieldOptions>`_

        """
        return self.client.delete(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}/options", params=params
        )

    def get_channels_missing_attribute_value(
        self, group_name: str, object_type: str, field_id: str, page: int | None = None, per_page: int | None = None
    ):
        """List channels missing a value for a channel attribute

        group_name: The name of the property group. Only ``access_control`` is supported.
        object_type: The type of object the property field applies to. Only ``channel`` is supported.
        field_id: Property field ID
        page: The page to select. Default: ``0`` (applied server-side when omitted)
        per_page: The number of channels per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (properties - GetChannelsMissingAttributeValue) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelsMissingAttributeValue>`_

        """
        __params = {"page": page, "per_page": per_page}
        return self.client.get(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}/missing_values", params=__params
        )

    def get_channel_attribute_compliance_summary(self, group_name: str, object_type: str, field_id: str):
        """Summarize channels missing a value for a channel attribute

        group_name: The name of the property group. Only ``access_control`` is supported.
        object_type: The type of object the property field applies to. Only ``channel`` is supported.
        field_id: Property field ID

        `Read in Mattermost API docs (properties - GetChannelAttributeComplianceSummary) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelAttributeComplianceSummary>`_

        """
        return self.client.get(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}/missing_values/summary"
        )

    def notify_channel_admins_of_missing_attribute_value(self, group_name: str, object_type: str, field_id: str):
        """Notify channel admins about a missing channel attribute value

        group_name: The name of the property group. Only ``access_control`` is supported.
        object_type: The type of object the property field applies to. Only ``channel`` is supported.
        field_id: Property field ID

        `Read in Mattermost API docs (properties - NotifyChannelAdminsOfMissingAttributeValue) <https://developers.mattermost.com/api-documentation/#/operations/NotifyChannelAdminsOfMissingAttributeValue>`_

        """
        return self.client.post(
            f"/api/v4/properties/groups/{group_name}/{object_type}/fields/{field_id}/missing_values/notify"
        )

    def get_property_values(
        self,
        group_name: str,
        object_type: str,
        target_id: str,
        since: int | None = None,
        cursor_id: str | None = None,
        cursor_create_at: int | None = None,
        cursor_update_at: int | None = None,
        per_page: int | None = None,
    ):
        """Get property values for a target

        group_name: The name of the property group
        object_type: The type of object
        target_id: The ID of the target object
        since: Unix timestamp in milliseconds. When greater than 0, returns values with ``update_at`` greater than or equal to this value, including tombstones.

        cursor_id: The ID of the last property value from the previous page, for cursor-based pagination.
        cursor_create_at: The ``create_at`` timestamp of the last property value from the previous page. Required alongside ``cursor_id`` when ``since`` is absent. Mutually exclusive with ``cursor_update_at``.

        cursor_update_at: The ``update_at`` timestamp of the last property value from the previous page. Required alongside ``cursor_id`` when ``since`` is present. Mutually exclusive with ``cursor_create_at``.

        per_page: The number of property values per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (properties - GetPropertyValues) <https://developers.mattermost.com/api-documentation/#/operations/GetPropertyValues>`_

        """
        __params = {
            "since": since,
            "cursor_id": cursor_id,
            "cursor_create_at": cursor_create_at,
            "cursor_update_at": cursor_update_at,
            "per_page": per_page,
        }
        return self.client.get(
            f"/api/v4/properties/groups/{group_name}/{object_type}/values/{target_id}", params=__params
        )

    def update_property_values(self, group_name: str, object_type: str, target_id: str, options: list[dict[str, Any]]):
        """Update property values for a target

        group_name: The name of the property group
        object_type: The type of object
        target_id: The ID of the target object

        `Read in Mattermost API docs (properties - UpdatePropertyValues) <https://developers.mattermost.com/api-documentation/#/operations/UpdatePropertyValues>`_

        """
        return self.client.patch(
            f"/api/v4/properties/groups/{group_name}/{object_type}/values/{target_id}", options=options
        )

    def get_system_property_values(
        self,
        group_name: str,
        since: int | None = None,
        cursor_id: str | None = None,
        cursor_create_at: int | None = None,
        cursor_update_at: int | None = None,
        per_page: int | None = None,
    ):
        """Get property values for the system

        group_name: The name of the property group
        since: Unix timestamp in milliseconds. When greater than 0, returns values with ``update_at`` greater than or equal to this value, including tombstones.

        cursor_id: The ID of the last property value from the previous page, for cursor-based pagination.
        cursor_create_at: The ``create_at`` timestamp of the last property value from the previous page. Required alongside ``cursor_id`` when ``since`` is absent. Mutually exclusive with ``cursor_update_at``.

        cursor_update_at: The ``update_at`` timestamp of the last property value from the previous page. Required alongside ``cursor_id`` when ``since`` is present. Mutually exclusive with ``cursor_create_at``.

        per_page: The number of property values per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (properties - GetSystemPropertyValues) <https://developers.mattermost.com/api-documentation/#/operations/GetSystemPropertyValues>`_

        """
        __params = {
            "since": since,
            "cursor_id": cursor_id,
            "cursor_create_at": cursor_create_at,
            "cursor_update_at": cursor_update_at,
            "per_page": per_page,
        }
        return self.client.get(f"/api/v4/properties/groups/{group_name}/system/values", params=__params)

    def update_system_property_values(self, group_name: str, options: list[dict[str, Any]]):
        """Update property values for the system

        group_name: The name of the property group

        `Read in Mattermost API docs (properties - UpdateSystemPropertyValues) <https://developers.mattermost.com/api-documentation/#/operations/UpdateSystemPropertyValues>`_

        """
        return self.client.patch(f"/api/v4/properties/groups/{group_name}/system/values", options=options)
