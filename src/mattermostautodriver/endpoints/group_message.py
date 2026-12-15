from ._base import Base, FileType
from typing import Any

__all__ = ["GroupMessage"]


class GroupMessage(Base):

    def get_group_message_members_common_teams(self, channel_id: str):
        """Get common teams for members of a Group Message.

        channel_id: Channel GUID

        `Read in Mattermost API docs (group_message - GetGroupMessageMembersCommonTeams) <https://developers.mattermost.com/api-documentation/#/operations/GetGroupMessageMembersCommonTeams>`_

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


        `Read in Mattermost API docs (group_message - ConvertGroupMessageToChannel) <https://developers.mattermost.com/api-documentation/#/operations/ConvertGroupMessageToChannel>`_

        """
        __options = {
            "channel_id": channel_id,
            "team_id": team_id,
            "name": name,
            "display_name": display_name,
            "property_values": property_values,
        }
        return self.client.post(f"/api/v4/channels/{channel_id}/convert_to_channel", options=__options)
