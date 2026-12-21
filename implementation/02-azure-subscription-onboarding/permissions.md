# Permissions and ownership

| Activity | Access to review |
|---|---|
| Read security posture | Security Reader at approved scope; resource Reader as needed for inventory |
| Provider registration | Microsoft.Security/register/action at subscription scope |
| Enable or disable plans | Security Admin, Contributor or Owner at the approved subscription, according to the documented plan permissions |
| Full CSPM components | Subscription Owner where required for scanner authorization; temporary access through approved elevation |
| ARM deployment | Deployment operations plus plan write rights |
| Defender portal environment connector | Applicable Defender unified RBAC Core security settings management and Azure-side delegation as documented |
| Billing review | Approved Cost Management/billing access |

Do not grant standing Owner just to read recommendations. Security Admin may enable the plan but cannot necessarily grant the permissions needed by agentless scanning. Microsoft documents that the Subscription Owner is needed to enable all CSPM capabilities. Review actual feature-specific permissions and current portal onboarding model before granting anything. Separate deployment identity, scanner service permissions and SOC read access.

Record the change owner, intended scope, approvals, expiration and component authorization. Use PIM where available. This project does not assign roles or grant scanner access.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/permissions
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/tutorial-enable-cspm-plan
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-portal/connect-azure-environments-defender-portal
