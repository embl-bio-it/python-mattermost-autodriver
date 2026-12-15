from ._base import Base, FileType
from typing import Any

__all__ = ["Channels"]


class Channels(Base):

    def mark_all_team_channels_read(self, user_id: str, team_id: str):
        """Mark all channels and threads in a team as read

        user_id: User ID to mark channels as read for
        team_id: Team ID to mark all channels as read in

        `Read in Mattermost API docs (channels - MarkAllTeamChannelsRead) <https://developers.mattermost.com/api-documentation/#/operations/MarkAllTeamChannelsRead>`_

        """
        return self.client.put(f"/api/v4/users/{user_id}/teams/{team_id}/read")

    def get_all_channels(
        self,
        not_associated_to_group: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
        exclude_default_channels: bool | None = None,
        include_deleted: bool | None = None,
        include_total_count: bool | None = None,
        exclude_policy_constrained: bool | None = None,
    ):
        """Get a list of all channels

        not_associated_to_group: A group id to exclude channels that are associated with that group via GroupChannel records. This can also be left blank with ``not_associated_to_group=``.
        page: The page to select. Default: ``0`` (applied server-side when omitted)
        per_page: The number of channels per page. Default: ``0`` (applied server-side when omitted)
        exclude_default_channels: Whether to exclude default channels (ex Town Square, Off-Topic) from the results. Default: ``False`` (applied server-side when omitted)
        include_deleted: Include channels that have been archived. This correlates to the ``DeleteAt`` flag being set in the database. Default: ``False`` (applied server-side when omitted)
        include_total_count: Appends a total count of returned channels inside the response object - ex: ``{ "channels": [], "total_count" : 0 }``. Default: ``False`` (applied server-side when omitted)
        exclude_policy_constrained: If set to true, channels which are part of a data retention policy will be excluded. The ``sysconsole_read_compliance`` permission is required to use this parameter.
        *Minimum server version*: 5.35

        Default: ``False`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetAllChannels) <https://developers.mattermost.com/api-documentation/#/operations/GetAllChannels>`_

        """
        __params = {
            "not_associated_to_group": not_associated_to_group,
            "page": page,
            "per_page": per_page,
            "exclude_default_channels": exclude_default_channels,
            "include_deleted": include_deleted,
            "include_total_count": include_total_count,
            "exclude_policy_constrained": exclude_policy_constrained,
        }
        return self.client.get("""/api/v4/channels""", params=__params)

    def create_channel(
        self,
        team_id: str,
        name: str,
        display_name: str,
        type: str,
        purpose: str | None = None,
        header: str | None = None,
        managed_category_name: str | None = None,
        default_category_name: str | None = None,
        property_values: list[dict[str, Any]] | None = None,
    ):
        """Create a channel

        team_id: The team ID of the team to create the channel on
        name: The unique handle for the channel, will be present in the channel URL
        display_name: The non-unique UI name for the channel
        purpose: A short description of the purpose of the channel
        header: Markdown-formatted text to display in the header of the channel
        type: 'O' for a public channel, 'P' for a private channel
        managed_category_name: The name of the managed category to assign this channel to. Requires an Enterprise license and the ``ManagedChannelCategories`` feature flag to be enabled.
        default_category_name: Default sidebar category name for members when joining this channel. Requires ``EnableChannelCategorySorting`` to be enabled on the server.
        property_values: Channel attribute values to set when the channel is created (minimum server version 12.0). Each ``field_id`` must be a channel attribute: a field in the ``access_control`` property group with ``object_type`` ``channel`` and ``target_type`` ``system``. Returns 400 for an unknown or repeated ``field_id`` or an attribute that isn't enabled or licensed on the server, and 403 for a field the caller isn't allowed to set.


        `Read in Mattermost API docs (channels - CreateChannel) <https://developers.mattermost.com/api-documentation/#/operations/CreateChannel>`_

        """
        __options = {
            "team_id": team_id,
            "name": name,
            "display_name": display_name,
            "purpose": purpose,
            "header": header,
            "type": type,
            "managed_category_name": managed_category_name,
            "default_category_name": default_category_name,
            "property_values": property_values,
        }
        return self.client.post("""/api/v4/channels""", options=__options)

    def create_direct_channel(self, options: list[str]):
        """Create a direct message channel
        `Read in Mattermost API docs (channels - CreateDirectChannel) <https://developers.mattermost.com/api-documentation/#/operations/CreateDirectChannel>`_

        """
        return self.client.post("""/api/v4/channels/direct""", options=options)

    def create_group_channel(self, options: list[str]):
        """Create a group message channel
        `Read in Mattermost API docs (channels - CreateGroupChannel) <https://developers.mattermost.com/api-documentation/#/operations/CreateGroupChannel>`_

        """
        return self.client.post("""/api/v4/channels/group""", options=options)

    def search_all_channels(
        self,
        term: str,
        not_associated_to_group: str | None = None,
        exclude_default_channels: bool | None = None,
        team_ids: list[str] | None = None,
        group_constrained: bool | None = None,
        exclude_group_constrained: bool | None = None,
        public: bool | None = None,
        private: bool | None = None,
        deleted: bool | None = None,
        page: str | None = None,
        per_page: str | None = None,
        exclude_policy_constrained: bool | None = None,
        include_search_by_id: bool | None = None,
        exclude_remote: bool | None = None,
        system_console: bool | None = None,
    ):
        """Search all private and open type channels across all teams

        term: The string to search in the channel name, display name, and purpose.
        not_associated_to_group: A group id to exclude channels that are associated to that group via GroupChannel records.
        exclude_default_channels: Exclude default channels from the results by setting this parameter to true.
        team_ids: Filters results to channels belonging to the given team ids

        *Minimum server version*: 5.26

        group_constrained: Filters results to only return channels constrained to a group

        *Minimum server version*: 5.26

        exclude_group_constrained: Filters results to exclude channels constrained to a group

        *Minimum server version*: 5.26

        public: Filters results to only return Public / Open channels, can be used in conjunction with ``private`` to return both ``public`` and ``private`` channels

        *Minimum server version*: 5.26

        private: Filters results to only return Private channels, can be used in conjunction with ``public`` to return both ``private`` and ``public`` channels

        *Minimum server version*: 5.26

        deleted: Filters results to only return deleted / archived channels

        *Minimum server version*: 5.26

        page: The page number to return, if paginated. If this parameter is not present with the ``per_page`` parameter then the results will be returned un-paged.
        per_page: The number of entries to return per page, if paginated. If this parameter is not present with the ``page`` parameter then the results will be returned un-paged.
        exclude_policy_constrained: If set to true, only channels which do not have a granular retention policy assigned to them will be returned. The ``sysconsole_read_compliance_data_retention`` permission is required to use this parameter.
        *Minimum server version*: 5.35

        Default: ``False`` (applied server-side when omitted)
        include_search_by_id: If set to true, returns channels where given search 'term' matches channel ID.
        *Minimum server version*: 5.35

        Default: ``False`` (applied server-side when omitted)
        exclude_remote: If set to true, only returns channels that are local to this server.
        *Minimum server version*: 10.2

        Default: ``False`` (applied server-side when omitted)
        system_console: Is the request from system_console. If this is set to true, it filters channels by the logged in user. Default: ``True`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - SearchAllChannels) <https://developers.mattermost.com/api-documentation/#/operations/SearchAllChannels>`_

        """
        __params = {"system_console": system_console}
        __options = {
            "term": term,
            "not_associated_to_group": not_associated_to_group,
            "exclude_default_channels": exclude_default_channels,
            "team_ids": team_ids,
            "group_constrained": group_constrained,
            "exclude_group_constrained": exclude_group_constrained,
            "public": public,
            "private": private,
            "deleted": deleted,
            "page": page,
            "per_page": per_page,
            "exclude_policy_constrained": exclude_policy_constrained,
            "include_search_by_id": include_search_by_id,
            "exclude_remote": exclude_remote,
        }
        return self.client.post("""/api/v4/channels/search""", params=__params, options=__options)

    def search_group_channels(self, term: str):
        """Search Group Channels

        term: The search term to match against the members' usernames of the group channels

        `Read in Mattermost API docs (channels - SearchGroupChannels) <https://developers.mattermost.com/api-documentation/#/operations/SearchGroupChannels>`_

        """
        __options = {"term": term}
        return self.client.post("""/api/v4/channels/group/search""", options=__options)

    def get_public_channels_by_ids_for_team(self, team_id: str, options: list[str]):
        """Get a list of channels by ids

        team_id: Team GUID

        `Read in Mattermost API docs (channels - GetPublicChannelsByIdsForTeam) <https://developers.mattermost.com/api-documentation/#/operations/GetPublicChannelsByIdsForTeam>`_

        """
        return self.client.post(f"/api/v4/teams/{team_id}/channels/ids", options=options)

    def get_channel_members_timezones(self, channel_id: str):
        """Get timezones in a channel

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetChannelMembersTimezones) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelMembersTimezones>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/timezones")

    def get_channel(self, channel_id: str):
        """Get a channel

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetChannel) <https://developers.mattermost.com/api-documentation/#/operations/GetChannel>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}")

    def update_channel(
        self,
        channel_id: str,
        id: str,
        name: str | None = None,
        display_name: str | None = None,
        purpose: str | None = None,
        header: str | None = None,
        group_constrained: bool | None = None,
    ):
        """Update a channel

        channel_id: Channel GUID
        id: The channel's id, not updatable
        name: The unique handle for the channel, will be present in the channel URL
        display_name: The non-unique UI name for the channel
        purpose: A short description of the purpose of the channel
        header: Markdown-formatted text to display in the header of the channel
        group_constrained: When true, only members of the linked groups can join the channel. Changing it requires ``manage_channel_roles``, and it can only be set to true when at least one group is linked to the channel.

        `Read in Mattermost API docs (channels - UpdateChannel) <https://developers.mattermost.com/api-documentation/#/operations/UpdateChannel>`_

        """
        __options = {
            "id": id,
            "name": name,
            "display_name": display_name,
            "purpose": purpose,
            "header": header,
            "group_constrained": group_constrained,
        }
        return self.client.put(f"/api/v4/channels/{channel_id}", options=__options)

    def delete_channel(self, channel_id: str):
        """Delete a channel

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - DeleteChannel) <https://developers.mattermost.com/api-documentation/#/operations/DeleteChannel>`_

        """
        return self.client.delete(f"/api/v4/channels/{channel_id}")

    def patch_channel(
        self,
        channel_id: str,
        name: str | None = None,
        display_name: str | None = None,
        purpose: str | None = None,
        header: str | None = None,
        group_constrained: bool | None = None,
        autotranslation: bool | None = None,
        banner_info: Any | None = None,
        managed_category_name: str | None = None,
        default_category_name: str | None = None,
    ):
        """Patch a channel

        channel_id: Channel ID
        name: The unique handle for the channel, will be present in the channel URL. Cannot be updated for direct or group message channels. Cannot be changed for the default channel (e.g. Town Square).
        display_name: The non-unique UI name for the channel. Cannot be updated for direct or group message channels.
        purpose: A short description of the purpose of the channel. Cannot be updated for direct or group message channels.
        header: Markdown-formatted text to display in the header of the channel
        group_constrained: When true, only members of the linked LDAP groups can join the channel. Only applicable to public and private channels. Changing it requires ``manage_channel_roles``, and it can only be set to true when at least one group is linked to the channel.
        autotranslation: Enable or disable automatic message translation in the channel. Requires the auto-translation feature and appropriate channel permission. May be restricted for direct and group message channels by server configuration.
        banner_info:
        managed_category_name: The name of the managed category to assign this channel to. Set to an empty string to clear. Requires an Enterprise license and the ``ManagedChannelCategories`` feature flag to be enabled.
        default_category_name: Default sidebar category name for members when joining this channel. Set to an empty string to clear. Requires ``EnableChannelCategorySorting`` to be enabled on the server.

        `Read in Mattermost API docs (channels - PatchChannel) <https://developers.mattermost.com/api-documentation/#/operations/PatchChannel>`_

        """
        __options = {
            "name": name,
            "display_name": display_name,
            "purpose": purpose,
            "header": header,
            "group_constrained": group_constrained,
            "autotranslation": autotranslation,
            "banner_info": banner_info,
            "managed_category_name": managed_category_name,
            "default_category_name": default_category_name,
        }
        return self.client.put(f"/api/v4/channels/{channel_id}/patch", options=__options)

    def update_channel_privacy(
        self, channel_id: str, privacy: str, property_values: list[dict[str, Any]] | None = None
    ):
        """Update channel's privacy

        channel_id: Channel GUID
        privacy: Channel privacy setting: 'O' for a public channel, 'P' for a private channel
        property_values: Channel attribute values to set with the new privacy (minimum server version 12.2). Each ``field_id`` must be a channel attribute: a field in the ``access_control`` property group with ``object_type`` ``channel`` and ``target_type`` ``system``. A required attribute the caller can set needs a value, either already on the channel or supplied here. Returns 400 for an unknown or repeated ``field_id``, an attribute that isn't enabled or licensed on the server, or a required attribute left without a value, and 403 for a field the caller isn't allowed to set.


        `Read in Mattermost API docs (channels - UpdateChannelPrivacy) <https://developers.mattermost.com/api-documentation/#/operations/UpdateChannelPrivacy>`_

        """
        __options = {"privacy": privacy, "property_values": property_values}
        return self.client.put(f"/api/v4/channels/{channel_id}/privacy", options=__options)

    def restore_channel(self, channel_id: str, property_values: list[dict[str, Any]] | None = None):
        """Restore a channel

        channel_id: Channel GUID
        property_values: Channel attribute values to set with the restored channel (minimum server version 12.2). Each ``field_id`` must be a channel attribute: a field in the ``access_control`` property group with ``object_type`` ``channel`` and ``target_type`` ``system``. A required attribute the caller can set needs a value, either already on the channel or supplied here. Returns 400 for an unknown or repeated ``field_id``, an attribute that isn't enabled or licensed on the server, or a required attribute left without a value, and 403 for a field the caller isn't allowed to set.


        `Read in Mattermost API docs (channels - RestoreChannel) <https://developers.mattermost.com/api-documentation/#/operations/RestoreChannel>`_

        """
        __options = {"property_values": property_values}
        return self.client.post(f"/api/v4/channels/{channel_id}/restore", options=__options)

    def move_channel(self, channel_id: str, team_id: str, force: bool | None = None):
        """Move a channel

        channel_id: Channel GUID
        team_id:
        force: Remove members those are not member of target team before moving the channel.

        `Read in Mattermost API docs (channels - MoveChannel) <https://developers.mattermost.com/api-documentation/#/operations/MoveChannel>`_

        """
        __options = {"team_id": team_id, "force": force}
        return self.client.post(f"/api/v4/channels/{channel_id}/move", options=__options)

    def get_channel_stats(self, channel_id: str):
        """Get channel statistics

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetChannelStats) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelStats>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/stats")

    def get_pinned_posts(self, channel_id: str):
        """Get a channel's pinned posts

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetPinnedPosts) <https://developers.mattermost.com/api-documentation/#/operations/GetPinnedPosts>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/pinned")

    def get_public_channels_for_team(self, team_id: str, page: int | None = None, per_page: int | None = None):
        """Get public channels

        team_id: Team GUID
        page: The page to select. Default: ``0`` (applied server-side when omitted)
        per_page: The number of public channels per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetPublicChannelsForTeam) <https://developers.mattermost.com/api-documentation/#/operations/GetPublicChannelsForTeam>`_

        """
        __params = {"page": page, "per_page": per_page}
        return self.client.get(f"/api/v4/teams/{team_id}/channels", params=__params)

    def get_private_channels_for_team(self, team_id: str, page: int | None = None, per_page: int | None = None):
        """Get private channels

        team_id: Team GUID
        page: The page to select. Default: ``0`` (applied server-side when omitted)
        per_page: The number of private channels per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetPrivateChannelsForTeam) <https://developers.mattermost.com/api-documentation/#/operations/GetPrivateChannelsForTeam>`_

        """
        __params = {"page": page, "per_page": per_page}
        return self.client.get(f"/api/v4/teams/{team_id}/channels/private", params=__params)

    def get_recommended_channels_for_team(self, team_id: str):
        """Get recommended public channels for the current user

        team_id: Team GUID

        `Read in Mattermost API docs (channels - GetRecommendedChannelsForTeam) <https://developers.mattermost.com/api-documentation/#/operations/GetRecommendedChannelsForTeam>`_

        """
        return self.client.get(f"/api/v4/teams/{team_id}/channels/recommended")

    def get_deleted_channels_for_team(self, team_id: str, page: int | None = None, per_page: int | None = None):
        """Get deleted channels

        team_id: Team GUID
        page: The page to select. Default: ``0`` (applied server-side when omitted)
        per_page: The number of public channels per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetDeletedChannelsForTeam) <https://developers.mattermost.com/api-documentation/#/operations/GetDeletedChannelsForTeam>`_

        """
        __params = {"page": page, "per_page": per_page}
        return self.client.get(f"/api/v4/teams/{team_id}/channels/deleted", params=__params)

    def autocomplete_channels_for_team(self, team_id: str, name: str):
        """Autocomplete channels

        team_id: Team GUID
        name: Name or display name

        `Read in Mattermost API docs (channels - AutocompleteChannelsForTeam) <https://developers.mattermost.com/api-documentation/#/operations/AutocompleteChannelsForTeam>`_

        """
        __params = {"name": name}
        return self.client.get(f"/api/v4/teams/{team_id}/channels/autocomplete", params=__params)

    def autocomplete_channels_for_team_for_search(self, team_id: str, name: str):
        """Autocomplete channels for search

        team_id: Team GUID
        name: Name or display name

        `Read in Mattermost API docs (channels - AutocompleteChannelsForTeamForSearch) <https://developers.mattermost.com/api-documentation/#/operations/AutocompleteChannelsForTeamForSearch>`_

        """
        __params = {"name": name}
        return self.client.get(f"/api/v4/teams/{team_id}/channels/search_autocomplete", params=__params)

    def get_managed_categories(self, team_id: str):
        """Get managed category mappings

        team_id: Team ID

        `Read in Mattermost API docs (channels - GetManagedCategories) <https://developers.mattermost.com/api-documentation/#/operations/GetManagedCategories>`_

        """
        return self.client.get(f"/api/v4/teams/{team_id}/channels/managed_categories")

    def search_channels(self, team_id: str, term: str):
        """Search channels

        team_id: Team GUID
        term: The search term to match against the name or display name of channels

        `Read in Mattermost API docs (channels - SearchChannels) <https://developers.mattermost.com/api-documentation/#/operations/SearchChannels>`_

        """
        __options = {"term": term}
        return self.client.post(f"/api/v4/teams/{team_id}/channels/search", options=__options)

    def get_channel_by_name(self, team_id: str, channel_name: str, include_deleted: bool | None = None):
        """Get a channel by name

        team_id: Team GUID
        channel_name: Channel Name
        include_deleted: Defines if deleted channels should be returned or not (Mattermost Server 5.26.0+) Default: ``False`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetChannelByName) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelByName>`_

        """
        __params = {"include_deleted": include_deleted}
        return self.client.get(f"/api/v4/teams/{team_id}/channels/name/{channel_name}", params=__params)

    def get_channel_by_name_for_team_name(self, team_name: str, channel_name: str, include_deleted: bool | None = None):
        """Get a channel by name and team name

        team_name: Team Name
        channel_name: Channel Name
        include_deleted: Defines if deleted channels should be returned or not (Mattermost Server 5.26.0+) Default: ``False`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetChannelByNameForTeamName) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelByNameForTeamName>`_

        """
        __params = {"include_deleted": include_deleted}
        return self.client.get(f"/api/v4/teams/name/{team_name}/channels/name/{channel_name}", params=__params)

    def get_channel_members(self, channel_id: str, page: int | None = None, per_page: int | None = None):
        """Get channel members

        channel_id: Channel GUID
        page: The page to select. Default: ``0`` (applied server-side when omitted)
        per_page: The number of members per page. Default: ``60`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetChannelMembers) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelMembers>`_

        """
        __params = {"page": page, "per_page": per_page}
        return self.client.get(f"/api/v4/channels/{channel_id}/members", params=__params)

    def add_channel_member(
        self,
        channel_id: str,
        user_id: str | None = None,
        user_ids: list[str] | None = None,
        post_root_id: str | None = None,
    ):
        """Add user(s) to channel

        channel_id: The channel ID
        user_id: The ID of user to add into the channel, for backwards compatibility.
        user_ids: The IDs of users to add into the channel, required if 'user_id' doess not exist.
        post_root_id: The ID of root post where link to add channel member originates

        `Read in Mattermost API docs (channels - AddChannelMember) <https://developers.mattermost.com/api-documentation/#/operations/AddChannelMember>`_

        """
        __options = {"user_id": user_id, "user_ids": user_ids, "post_root_id": post_root_id}
        return self.client.post(f"/api/v4/channels/{channel_id}/members", options=__options)

    def set_channel_members(
        self,
        channel_id: str,
        members: list[str],
        channel_admins: list[str] | None = None,
        batch_size: int | None = None,
        batch_delay_ms: int | None = None,
    ):
        """Set channel members

        channel_id: Channel GUID
        members: User IDs for the desired channel membership. The final membership is the union of ``members`` and ``channel_admins``.
        channel_admins: User IDs that should have the channel admin role. Users listed here are automatically included in the desired membership (they do not need to also appear in ``members``). When null or omitted, existing admin roles are preserved for members who remain in the channel. When present (including empty array), admin roles are set declaratively.
        batch_size: Number of add/remove operations per batch. Default: ``100`` (applied server-side when omitted)
        batch_delay_ms: Milliseconds to pause between batches, giving the server time to process websocket events and plugin hooks. Default: ``500`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - SetChannelMembers) <https://developers.mattermost.com/api-documentation/#/operations/SetChannelMembers>`_

        """
        __params = {"batch_size": batch_size, "batch_delay_ms": batch_delay_ms}
        __options = {"members": members, "channel_admins": channel_admins}
        return self.client.put(f"/api/v4/channels/{channel_id}/members", params=__params, options=__options)

    def get_channel_members_by_ids(self, channel_id: str, options: list[str]):
        """Get channel members by ids

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetChannelMembersByIds) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelMembersByIds>`_

        """
        return self.client.post(f"/api/v4/channels/{channel_id}/members/ids", options=options)

    def get_channel_member(self, channel_id: str, user_id: str):
        """Get channel member

        channel_id: Channel GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - GetChannelMember) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelMember>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/members/{user_id}")

    def remove_user_from_channel(self, channel_id: str, user_id: str):
        """Remove user from channel

        channel_id: Channel GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - RemoveUserFromChannel) <https://developers.mattermost.com/api-documentation/#/operations/RemoveUserFromChannel>`_

        """
        return self.client.delete(f"/api/v4/channels/{channel_id}/members/{user_id}")

    def update_channel_roles(self, channel_id: str, user_id: str, roles: str):
        """Update channel roles

        channel_id: Channel GUID
        user_id: User GUID
        roles:

        `Read in Mattermost API docs (channels - UpdateChannelRoles) <https://developers.mattermost.com/api-documentation/#/operations/UpdateChannelRoles>`_

        """
        __options = {"roles": roles}
        return self.client.put(f"/api/v4/channels/{channel_id}/members/{user_id}/roles", options=__options)

    def update_channel_member_scheme_roles(self, channel_id: str, user_id: str, scheme_admin: bool, scheme_user: bool):
        """Update the scheme-derived roles of a channel member.

        channel_id: Channel GUID
        user_id: User GUID
        scheme_admin:
        scheme_user:

        `Read in Mattermost API docs (channels - UpdateChannelMemberSchemeRoles) <https://developers.mattermost.com/api-documentation/#/operations/UpdateChannelMemberSchemeRoles>`_

        """
        __options = {"scheme_admin": scheme_admin, "scheme_user": scheme_user}
        return self.client.put(f"/api/v4/channels/{channel_id}/members/{user_id}/schemeRoles", options=__options)

    def update_channel_notify_props(self, channel_id: str, user_id: str, options: Any):
        """Update channel notifications

        channel_id: Channel GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - UpdateChannelNotifyProps) <https://developers.mattermost.com/api-documentation/#/operations/UpdateChannelNotifyProps>`_

        """
        return self.client.put(f"/api/v4/channels/{channel_id}/members/{user_id}/notify_props", options=options)

    def update_channel_member_autotranslation(self, channel_id: str, user_id: str, autotranslation_disabled: bool):
        """Update channel member autotranslation setting

        channel_id: Channel GUID
        user_id: User GUID
        autotranslation_disabled: Whether to disable autotranslation for the user in this channel

        `Read in Mattermost API docs (channels - UpdateChannelMemberAutotranslation) <https://developers.mattermost.com/api-documentation/#/operations/UpdateChannelMemberAutotranslation>`_

        """
        __options = {"autotranslation_disabled": autotranslation_disabled}
        return self.client.put(f"/api/v4/channels/{channel_id}/members/{user_id}/autotranslation", options=__options)

    def mark_channels_read_for_user(self, user_id: str, options: list[str]):
        """Mark multiple channels as read

        user_id: User ID to mark channels read for

        `Read in Mattermost API docs (channels - MarkChannelsReadForUser) <https://developers.mattermost.com/api-documentation/#/operations/MarkChannelsReadForUser>`_

        """
        return self.client.post(f"/api/v4/channels/members/{user_id}/mark_read", options=options)

    def get_channels_member_count(self, options: list[str]):
        """Get member counts for multiple channels
        `Read in Mattermost API docs (channels - GetChannelsMemberCount) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelsMemberCount>`_

        """
        return self.client.post("""/api/v4/channels/stats/member_count""", options=options)

    def view_channel(self, user_id: str, channel_id: str, prev_channel_id: str | None = None):
        """View channel

        user_id: User ID to perform the view action for
        channel_id: The channel ID that is being viewed. Use a blank string to indicate that all channels have lost focus.
        prev_channel_id: The channel ID of the previous channel, used when switching channels. Providing this ID will cause push notifications to clear on the channel being switched to.

        `Read in Mattermost API docs (channels - ViewChannel) <https://developers.mattermost.com/api-documentation/#/operations/ViewChannel>`_

        """
        __options = {"channel_id": channel_id, "prev_channel_id": prev_channel_id}
        return self.client.post(f"/api/v4/channels/members/{user_id}/view", options=__options)

    def mark_all_direct_messages_read(self, user_id: str):
        """Mark all direct and group messages as read

        user_id: User ID to mark messages as read for

        `Read in Mattermost API docs (channels - MarkAllDirectMessagesRead) <https://developers.mattermost.com/api-documentation/#/operations/MarkAllDirectMessagesRead>`_

        """
        return self.client.put(f"/api/v4/channels/members/{user_id}/direct/read")

    def get_channel_members_for_user(self, user_id: str, team_id: str):
        """Get channel memberships and roles for a user

        user_id: User GUID
        team_id: Team GUID

        `Read in Mattermost API docs (channels - GetChannelMembersForUser) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelMembersForUser>`_

        """
        return self.client.get(f"/api/v4/users/{user_id}/teams/{team_id}/channels/members")

    def get_channels_for_team_for_user(
        self, user_id: str, team_id: str, include_deleted: bool | None = None, last_delete_at: int | None = None
    ):
        """Get channels for user

        user_id: User GUID
        team_id: Team GUID
        include_deleted: Defines if deleted channels should be returned or not Default: ``False`` (applied server-side when omitted)
        last_delete_at: Filters the deleted channels by this time in epoch format. Does not have any effect if include_deleted is set to false. Default: ``0`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetChannelsForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelsForTeamForUser>`_

        """
        __params = {"include_deleted": include_deleted, "last_delete_at": last_delete_at}
        return self.client.get(f"/api/v4/users/{user_id}/teams/{team_id}/channels", params=__params)

    def get_channels_for_user(
        self, user_id: str, last_delete_at: int | None = None, include_deleted: bool | None = None
    ):
        """Get all channels from all teams

        user_id: The ID of the user. This can also be "me" which will point to the current user.
        last_delete_at: Filters the deleted channels by this time in epoch format. Does not have any effect if include_deleted is set to false. Default: ``0`` (applied server-side when omitted)
        include_deleted: Defines if deleted channels should be returned or not Default: ``False`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetChannelsForUser) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelsForUser>`_

        """
        __params = {"last_delete_at": last_delete_at, "include_deleted": include_deleted}
        return self.client.get(f"/api/v4/users/{user_id}/channels", params=__params)

    def get_channel_unread(self, user_id: str, channel_id: str):
        """Get unread messages

        user_id: User GUID
        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetChannelUnread) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelUnread>`_

        """
        return self.client.get(f"/api/v4/users/{user_id}/channels/{channel_id}/unread")

    def update_channel_scheme(self, channel_id: str, scheme_id: str):
        """Set a channel's scheme

        channel_id: Channel GUID
        scheme_id: The ID of the scheme.

        `Read in Mattermost API docs (channels - UpdateChannelScheme) <https://developers.mattermost.com/api-documentation/#/operations/UpdateChannelScheme>`_

        """
        __options = {"scheme_id": scheme_id}
        return self.client.put(f"/api/v4/channels/{channel_id}/scheme", options=__options)

    def channel_members_minus_group_members(
        self, channel_id: str, group_ids: str, page: int | None = None, per_page: int | None = None
    ):
        """Channel members minus group members.

        channel_id: Channel GUID
        group_ids: A comma-separated list of group ids.
        page: The page to select. Default: ``0`` (applied server-side when omitted)
        per_page: The number of users per page. Default: ``0`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - ChannelMembersMinusGroupMembers) <https://developers.mattermost.com/api-documentation/#/operations/ChannelMembersMinusGroupMembers>`_

        """
        __params = {"group_ids": group_ids, "page": page, "per_page": per_page}
        return self.client.get(f"/api/v4/channels/{channel_id}/members_minus_group_members", params=__params)

    def get_channel_member_counts_by_group(self, channel_id: str, include_timezones: bool | None = None):
        """Channel members counts for each group that has atleast one member in the channel

        channel_id: Channel GUID
        include_timezones: Defines if member timezone counts should be returned or not Default: ``False`` (applied server-side when omitted)

        `Read in Mattermost API docs (channels - GetChannelMemberCountsByGroup) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelMemberCountsByGroup>`_

        """
        __params = {"include_timezones": include_timezones}
        return self.client.get(f"/api/v4/channels/{channel_id}/member_counts_by_group", params=__params)

    def get_channel_moderations(self, channel_id: str):
        """Get information about channel's moderation.

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetChannelModerations) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelModerations>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/moderations")

    def patch_channel_moderations(self, channel_id: str, options: Any):
        """Update a channel's moderation settings.

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - PatchChannelModerations) <https://developers.mattermost.com/api-documentation/#/operations/PatchChannelModerations>`_

        """
        return self.client.put(f"/api/v4/channels/{channel_id}/moderations/patch", options=options)

    def get_sidebar_categories_for_team_for_user(self, team_id: str, user_id: str):
        """Get user's sidebar categories

        team_id: Team GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - GetSidebarCategoriesForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/GetSidebarCategoriesForTeamForUser>`_

        """
        return self.client.get(f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories")

    def create_sidebar_category_for_team_for_user(self, team_id: str, user_id: str, options: Any):
        """Create user's sidebar category

        team_id: Team GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - CreateSidebarCategoryForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/CreateSidebarCategoryForTeamForUser>`_

        """
        return self.client.post(f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories", options=options)

    def update_sidebar_categories_for_team_for_user(self, team_id: str, user_id: str, options: list[Any]):
        """Update user's sidebar categories

        team_id: Team GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - UpdateSidebarCategoriesForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/UpdateSidebarCategoriesForTeamForUser>`_

        """
        return self.client.put(f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories", options=options)

    def get_sidebar_category_order_for_team_for_user(self, team_id: str, user_id: str):
        """Get user's sidebar category order

        team_id: Team GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - GetSidebarCategoryOrderForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/GetSidebarCategoryOrderForTeamForUser>`_

        """
        return self.client.get(f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories/order")

    def update_sidebar_category_order_for_team_for_user(self, team_id: str, user_id: str, options: list[str]):
        """Update user's sidebar category order

        team_id: Team GUID
        user_id: User GUID

        `Read in Mattermost API docs (channels - UpdateSidebarCategoryOrderForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/UpdateSidebarCategoryOrderForTeamForUser>`_

        """
        return self.client.put(f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories/order", options=options)

    def get_sidebar_category_for_team_for_user(self, team_id: str, user_id: str, category_id: str):
        """Get sidebar category

        team_id: Team GUID
        user_id: User GUID
        category_id: Category GUID

        `Read in Mattermost API docs (channels - GetSidebarCategoryForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/GetSidebarCategoryForTeamForUser>`_

        """
        return self.client.get(f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories/{category_id}")

    def update_sidebar_category_for_team_for_user(self, team_id: str, user_id: str, category_id: str, options: Any):
        """Update sidebar category

        team_id: Team GUID
        user_id: User GUID
        category_id: Category GUID

        `Read in Mattermost API docs (channels - UpdateSidebarCategoryForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/UpdateSidebarCategoryForTeamForUser>`_

        """
        return self.client.put(
            f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories/{category_id}", options=options
        )

    def remove_sidebar_category_for_team_for_user(self, team_id: str, user_id: str, category_id: str):
        """Delete sidebar category

        team_id: Team GUID
        user_id: User GUID
        category_id: Category GUID

        `Read in Mattermost API docs (channels - RemoveSidebarCategoryForTeamForUser) <https://developers.mattermost.com/api-documentation/#/operations/RemoveSidebarCategoryForTeamForUser>`_

        """
        return self.client.delete(f"/api/v4/users/{user_id}/teams/{team_id}/channels/categories/{category_id}")

    def get_group_message_members_common_teams(self, channel_id: str):
        """Get common teams for members of a Group Message.

        channel_id: Channel GUID

        `Read in Mattermost API docs (channels - GetGroupMessageMembersCommonTeams) <https://developers.mattermost.com/api-documentation/#/operations/GetGroupMessageMembersCommonTeams>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/common_teams")

    def convert_group_message_to_channel(
        self,
        channel_id: str,
        team_id: str,
        name: str | None = None,
        display_name: str | None = None,
        property_values: list[dict[str, Any]] | None = None,
    ):
        """Convert group message to private channel

        channel_id: Group message channel ID
        team_id:
        name: The unique handle for the converted channel
        display_name: The display name of the converted channel
        property_values: Channel attribute values to set with the converted channel (minimum server version 12.2). Each ``field_id`` must be a channel attribute: a field in the ``access_control`` property group with ``object_type`` ``channel`` and ``target_type`` ``system``. A required attribute the caller can set needs a value, either already on the channel or supplied here. Returns 400 for an unknown or repeated ``field_id``, an attribute that isn't enabled or licensed on the server, or a required attribute left without a value, and 403 for a field the caller isn't allowed to set.


        `Read in Mattermost API docs (channels - ConvertGroupMessageToChannel) <https://developers.mattermost.com/api-documentation/#/operations/ConvertGroupMessageToChannel>`_

        """
        __options = {
            "channel_id": channel_id,
            "team_id": team_id,
            "name": name,
            "display_name": display_name,
            "property_values": property_values,
        }
        return self.client.post(f"/api/v4/channels/{channel_id}/convert_to_channel", options=__options)

    def get_channel_access_control_attributes(self, channel_id: str):
        """Get access control attributes for a channel

        channel_id: The ID of the channel.

        `Read in Mattermost API docs (channels - GetChannelAccessControlAttributes) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelAccessControlAttributes>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/access_control/attributes")
