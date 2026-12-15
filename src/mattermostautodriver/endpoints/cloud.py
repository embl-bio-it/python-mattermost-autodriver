from ._base import Base, FileType
from typing import Any

__all__ = ["Cloud"]


class Cloud(Base):

    def get_cloud_limits(self):
        """Get cloud workspace limits
        `Read in Mattermost API docs (cloud - GetCloudLimits) <https://developers.mattermost.com/api-documentation/#/operations/GetCloudLimits>`_

        """
        return self.client.get("""/api/v4/cloud/limits""")

    def get_cloud_products(self):
        """Get cloud products
        `Read in Mattermost API docs (cloud - GetCloudProducts) <https://developers.mattermost.com/api-documentation/#/operations/GetCloudProducts>`_

        """
        return self.client.get("""/api/v4/cloud/products""")

    def get_cloud_customer(self):
        """Get cloud customer
        `Read in Mattermost API docs (cloud - GetCloudCustomer) <https://developers.mattermost.com/api-documentation/#/operations/GetCloudCustomer>`_

        """
        return self.client.get("""/api/v4/cloud/customer""")

    def validate_business_email(self, email: str):
        """Validate business email

        email:

        `Read in Mattermost API docs (cloud - ValidateBusinessEmail) <https://developers.mattermost.com/api-documentation/#/operations/ValidateBusinessEmail>`_

        """
        __options = {"email": email}
        return self.client.post("""/api/v4/cloud/validate-business-email""", options=__options)

    def validate_workspace_business_email(self):
        """Validate workspace business email
        `Read in Mattermost API docs (cloud - ValidateWorkspaceBusinessEmail) <https://developers.mattermost.com/api-documentation/#/operations/ValidateWorkspaceBusinessEmail>`_

        """
        return self.client.post("""/api/v4/cloud/validate-workspace-business-email""")

    def get_subscription(self):
        """Get cloud subscription
        `Read in Mattermost API docs (cloud - GetSubscription) <https://developers.mattermost.com/api-documentation/#/operations/GetSubscription>`_

        """
        return self.client.get("""/api/v4/cloud/subscription""")

    def get_endpoint_for_installation_information(self):
        """GET endpoint for Installation information
        `Read in Mattermost API docs (cloud - GetEndpointForInstallationInformation) <https://developers.mattermost.com/api-documentation/#/operations/GetEndpointForInstallationInformation>`_

        """
        return self.client.get("""/api/v4/cloud/installation""")

    def check_cws_connection(self):
        """Check CWS connection
        `Read in Mattermost API docs (cloud - CheckCWSConnection) <https://developers.mattermost.com/api-documentation/#/operations/CheckCWSConnection>`_

        """
        return self.client.get("""/api/v4/cloud/check-cws-connection""")

    def post_endpoint_for_cws_webhooks(self):
        """POST endpoint for CWS Webhooks
        `Read in Mattermost API docs (cloud - PostEndpointForCwsWebhooks) <https://developers.mattermost.com/api-documentation/#/operations/PostEndpointForCwsWebhooks>`_

        """
        return self.client.post("""/api/v4/cloud/webhook""")

    def get_preview_modal_data(self):
        """Get cloud preview modal data
        `Read in Mattermost API docs (cloud - GetPreviewModalData) <https://developers.mattermost.com/api-documentation/#/operations/GetPreviewModalData>`_

        """
        return self.client.get("""/api/v4/cloud/preview/modal_data""")
