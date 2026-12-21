# Troubleshooting

| Symptom | First check |
|---|---|
| P2 requested for only two existing servers | P2 subscription-level activation, full eligible estate, approved exclusions; P1 per-resource alternative |
| Subscription P2 but machine P1/Free | Resource override, enforcement, inherited state and actual scope |
| Azure VM visible but MDE missing | Plan, endpoint integration, OS support, VM agent, extension status and tenant |
| Arc server disconnected | Connected Machine agent, HTTPS/proxy, DNS, resource identity and service health |
| Extension succeeds but endpoint not reporting | Local sensor, connectivity and onboarding tenant; check device inventory |
| Trend Micro active and Defender active unexpectedly | Approved AV policy, actual mode, compatibility and tamper protection; coordinate with both owners |
| Linux MDE passive | Confirm intended policy, primary protection and actual EDR reporting |
| Agentless enabled but no scan | Supported resource/disks, exclusions, scanner access and scan cycle |
| VA records absent | MDE/agentless coverage, entitlement, software inventory and assessment refresh |
| Cost unexpected | Effective plan at all scopes, eligible machines, other plans, usage and billing |

Collect scoped extension logs and exact failure details through approved channels. Do not remove MDE extensions merely to offboard; deletion does not necessarily uninstall/offboard MDE. Use the supported offboarding process with the endpoint owner. Avoid disabling AV, deleting Arc identities or restarting production servers as generic fixes. Verify positive evidence after any change.
