# Azure Migration Cutover and Rollback Runbook

## 1. Cutover Procedure (Standard Maintenance Window)
| Step | Action | Owner | Verification |
| --- | --- | --- | --- |
| 1 | Freeze source application writes & drain load balancer | App Lead | Active connections = 0 |
| 2 | Trigger final Azure Migrate delta sync | Cloud Engineer | Replication lag = 0s |
| 3 | Power off source VM & trigger Azure Migrate Cutover | Cloud Engineer | Target Azure VM status = `Running` |
| 4 | Validate NIC, NSG, Private DNS, and Disk encryption | Network/SecOps | `Test-NetConnection` & DNS pass |
| 5 | Repoint DNS / Application Gateway / Front Door | Network Ops | Public/internal VIP resolves to Azure |
| 6 | Run `scripts/validate-network-and-health.ps1` | DevSecOps | All health checks return `PASS` |

## 2. Rollback Triggers (No-Go Criteria)
Initiate rollback immediately if any of the following occur within T+60 minutes of cutover:
- Critical database corruption or unrecoverable schema mismatch.
- Core application health checks fail beyond rollback decision checkpoint (T+45m).
- Unresolved ExpressRoute / Firewall routing asymmetry blocking Tier-1 traffic.

## 3. Rollback Procedure
1. **Revert DNS / Load Balancer:** Point DNS A/CNAME records and Gateway pools back to the original on-premises VIPs (60s TTL takes effect within 1-2 minutes).
2. **Power On Source Workload:** Boot the preserved, powered-off on-premises VM/database (since source VMs are retained untouched during hypercare).
3. **Resync Delta Changes (if writes occurred):** Export any post-cutover transactions from Azure target before stopping the Azure VM.
4. **Halt Cutover VM:** Stop/deallocate the Azure target VM to prevent split-brain writes and log an incident post-mortem.
