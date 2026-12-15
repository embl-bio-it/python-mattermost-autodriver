from ._base import Base, FileType
from typing import Any

__all__ = ["AccessControl"]


class AccessControl(Base):

    def create_access_control_policy(self, options: Any, team_id: str | None = None):
        """Create an access control policy

        team_id: For a ``parent`` policy, the ID of the team the policy belongs to. Required for a team admin. For a caller with the ``manage_system`` permission, it sets the policy's ``scope`` to that team when the request body doesn't set one.


        `Read in Mattermost API docs (access_control - CreateAccessControlPolicy) <https://developers.mattermost.com/api-documentation/#/operations/CreateAccessControlPolicy>`_

        """
        __params = {"team_id": team_id}
        return self.client.put("""/api/v4/access_control_policies""", params=__params, options=options)

    def check_access_control_policy_expression(
        self,
        expression: str | None = None,
        channelId: str | None = None,
        teamId: str | None = None,
        membership: bool | None = None,
    ):
        """Check an access control policy expression

        expression: The expression to check.
        channelId: The channel ID, required for channel admins.
        teamId: The team ID, required for team admins.
        membership: Check the expression as a membership rule. Also reports session attribute references and anything membership sync cannot evaluate, such as the ternary operator.

        `Read in Mattermost API docs (access_control - CheckAccessControlPolicyExpression) <https://developers.mattermost.com/api-documentation/#/operations/CheckAccessControlPolicyExpression>`_

        """
        __options = {"expression": expression, "channelId": channelId, "teamId": teamId, "membership": membership}
        return self.client.post("""/api/v4/access_control_policies/cel/check""", options=__options)

    def validate_expression_against_requester(
        self, expression: str, channelId: str | None = None, teamId: str | None = None
    ):
        """Validate if the current user matches a CEL expression

        expression: The CEL expression to validate against the current user.
        channelId: The channel ID for channel-specific permission checks (required for channel admins).
        teamId: The team ID, required for team admins.

        `Read in Mattermost API docs (access_control - ValidateExpressionAgainstRequester) <https://developers.mattermost.com/api-documentation/#/operations/ValidateExpressionAgainstRequester>`_

        """
        __options = {"expression": expression, "channelId": channelId, "teamId": teamId}
        return self.client.post("""/api/v4/access_control_policies/cel/validate_requester""", options=__options)

    def test_access_control_policy_expression(self, options: Any):
        """Test an access control policy expression
        `Read in Mattermost API docs (access_control - TestAccessControlPolicyExpression) <https://developers.mattermost.com/api-documentation/#/operations/TestAccessControlPolicyExpression>`_

        """
        return self.client.post("""/api/v4/access_control_policies/cel/test""", options=options)

    def simulate_access_control_policy_for_users(self, options: Any):
        """Simulate an access control policy decision for an explicit user list
        `Read in Mattermost API docs (access_control - SimulateAccessControlPolicyForUsers) <https://developers.mattermost.com/api-documentation/#/operations/SimulateAccessControlPolicyForUsers>`_

        """
        return self.client.post("""/api/v4/access_control_policies/cel/simulate_users""", options=options)

    def search_access_control_policies(self, options: Any):
        """Search access control policies
        `Read in Mattermost API docs (access_control - SearchAccessControlPolicies) <https://developers.mattermost.com/api-documentation/#/operations/SearchAccessControlPolicies>`_

        """
        return self.client.post("""/api/v4/access_control_policies/search""", options=options)

    def get_access_control_policy_autocomplete_fields(
        self,
        limit: int,
        after: str | None = None,
        channelId: str | None = None,
        team_id: str | None = None,
        include_resource_fields: bool | None = None,
    ):
        """Get autocomplete fields for access control policies

        after: The field ID to start after for pagination.
        limit: The maximum number of fields to return.
        channelId: The channel ID, required for channel admins. When set, channel attributes are included.

        team_id: The team ID, required for team admins.
        include_resource_fields: When ``true``, includes channel attributes, for editing a policy that isn't tied to a single channel, such as a ``parent`` policy. Default: ``False`` (applied server-side when omitted)

        `Read in Mattermost API docs (access_control - GetAccessControlPolicyAutocompleteFields) <https://developers.mattermost.com/api-documentation/#/operations/GetAccessControlPolicyAutocompleteFields>`_

        """
        __params = {
            "after": after,
            "limit": limit,
            "channelId": channelId,
            "team_id": team_id,
            "include_resource_fields": include_resource_fields,
        }
        return self.client.get("""/api/v4/access_control_policies/cel/autocomplete/fields""", params=__params)

    def get_access_control_policy(self, policy_id: str, channelId: str | None = None, team_id: str | None = None):
        """Get an access control policy

        policy_id: The ID of the access control policy.
        channelId: The ID of a channel that imports the policy, for reading a ``parent`` policy from that channel's settings.

        team_id: The team ID, required for team admins.

        `Read in Mattermost API docs (access_control - GetAccessControlPolicy) <https://developers.mattermost.com/api-documentation/#/operations/GetAccessControlPolicy>`_

        """
        __params = {"channelId": channelId, "team_id": team_id}
        return self.client.get(f"/api/v4/access_control_policies/{policy_id}", params=__params)

    def delete_access_control_policy(self, policy_id: str, team_id: str | None = None):
        """Delete an access control policy

        policy_id: The ID of the access control policy.
        team_id: The team ID, required for team admins.

        `Read in Mattermost API docs (access_control - DeleteAccessControlPolicy) <https://developers.mattermost.com/api-documentation/#/operations/DeleteAccessControlPolicy>`_

        """
        __params = {"team_id": team_id}
        return self.client.delete(f"/api/v4/access_control_policies/{policy_id}", params=__params)

    def update_access_control_policy_active_status(self, policy_id: str, active: bool):
        """Turn auto-add on or off for an access control policy

        policy_id: The ID of the access control policy.
        active: Set to "true" to turn auto-add on, "false" to turn it off.

        `Read in Mattermost API docs (access_control - UpdateAccessControlPolicyActiveStatus) <https://developers.mattermost.com/api-documentation/#/operations/UpdateAccessControlPolicyActiveStatus>`_

        """
        __params = {"active": active}
        return self.client.get(f"/api/v4/access_control_policies/{policy_id}/activate", params=__params)

    def assign_access_control_policy_to_channels(
        self,
        policy_id: str,
        channel_ids: list[str] | None = None,
        team_id: str | None = None,
        team_ids: list[str] | None = None,
    ):
        """Assign an access control policy to channels or teams

        policy_id: The ID of the access control policy.
        channel_ids: The IDs of the channels to assign the policy to.
        team_id: The ID of the team, required for a team admin. Every channel in ``channel_ids`` must be in this team.

        team_ids: The IDs of the teams to assign the policy to. Requires the ``manage_system`` permission.


        `Read in Mattermost API docs (access_control - AssignAccessControlPolicyToChannels) <https://developers.mattermost.com/api-documentation/#/operations/AssignAccessControlPolicyToChannels>`_

        """
        __options = {"channel_ids": channel_ids, "team_id": team_id, "team_ids": team_ids}
        return self.client.post(f"/api/v4/access_control_policies/{policy_id}/assign", options=__options)

    def unassign_access_control_policy_from_channels(
        self,
        policy_id: str,
        channel_ids: list[str] | None = None,
        team_id: str | None = None,
        team_ids: list[str] | None = None,
    ):
        """Unassign an access control policy from channels or teams

        policy_id: The ID of the access control policy.
        channel_ids: The IDs of the channels to unassign the policy from.
        team_id: The ID of the team, required for a team admin. Every channel in ``channel_ids`` must be in this team.

        team_ids: The IDs of the teams to unassign the policy from. Requires the ``manage_system`` permission.


        `Read in Mattermost API docs (access_control - UnassignAccessControlPolicyFromChannels) <https://developers.mattermost.com/api-documentation/#/operations/UnassignAccessControlPolicyFromChannels>`_

        """
        __params = {"channel_ids": channel_ids, "team_id": team_id, "team_ids": team_ids}
        return self.client.delete(f"/api/v4/access_control_policies/{policy_id}/unassign", params=__params)

    def get_channels_for_access_control_policy(
        self, policy_id: str, limit: int, team_id: str | None = None, after: str | None = None
    ):
        """Get channels for an access control policy

        policy_id: The ID of the access control policy.
        team_id: The team ID, required for team admins.
        after: The channel ID to start after for pagination.
        limit: The maximum number of channels to return.

        `Read in Mattermost API docs (access_control - GetChannelsForAccessControlPolicy) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelsForAccessControlPolicy>`_

        """
        __params = {"team_id": team_id, "after": after, "limit": limit}
        return self.client.get(f"/api/v4/access_control_policies/{policy_id}/resources/channels", params=__params)

    def search_channels_for_access_control_policy(
        self,
        policy_id: str,
        term: str | None = None,
        team_ids: list[str] | None = None,
        deleted: bool | None = None,
        include_deleted: bool | None = None,
        team_id: str | None = None,
    ):
        """Search channels for an access control policy

        policy_id: The ID of the access control policy.
        term: The string to search in the channel name, display name, and purpose.
        team_ids: Filters results to channels belonging to the given team ids. Ignored for a team admin, whose results are limited to the team given in ``team_id``.

        deleted: Filters results to only return deleted / archived channels.
        include_deleted: Whether to include deleted channels in the search results.
        team_id: The team ID, required for team admins.

        `Read in Mattermost API docs (access_control - SearchChannelsForAccessControlPolicy) <https://developers.mattermost.com/api-documentation/#/operations/SearchChannelsForAccessControlPolicy>`_

        """
        __params = {"team_id": team_id}
        __options = {"term": term, "team_ids": team_ids, "deleted": deleted, "include_deleted": include_deleted}
        return self.client.post(
            f"/api/v4/access_control_policies/{policy_id}/resources/channels/search", params=__params, options=__options
        )

    def get_channel_access_control_attributes(self, channel_id: str):
        """Get access control attributes for a channel

        channel_id: The ID of the channel.

        `Read in Mattermost API docs (access_control - GetChannelAccessControlAttributes) <https://developers.mattermost.com/api-documentation/#/operations/GetChannelAccessControlAttributes>`_

        """
        return self.client.get(f"/api/v4/channels/{channel_id}/access_control/attributes")

    def get_cel_visual_ast(self, options: Any):
        """Get the visual AST for a CEL expression
        `Read in Mattermost API docs (access_control - GetCELVisualAST) <https://developers.mattermost.com/api-documentation/#/operations/GetCELVisualAST>`_

        """
        return self.client.post("""/api/v4/access_control_policies/cel/visual_ast""", options=options)

    def update_access_control_policies_active(self, options: Any):
        """Turn auto-add on or off for access control policies
        `Read in Mattermost API docs (access_control - UpdateAccessControlPoliciesActive) <https://developers.mattermost.com/api-documentation/#/operations/UpdateAccessControlPoliciesActive>`_

        """
        return self.client.put("""/api/v4/access_control_policies/activate""", options=options)

    def search_access_control_decision_actions(self, options: Any):
        """Search allowed actions for the current user (render-time decision)
        `Read in Mattermost API docs (access_control - SearchAccessControlDecisionActions) <https://developers.mattermost.com/api-documentation/#/operations/SearchAccessControlDecisionActions>`_

        """
        return self.client.post("""/api/v4/access_control/decisions/actions/search""", options=options)
