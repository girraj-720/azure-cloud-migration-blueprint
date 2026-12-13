# Enterprise Migration Checklists

## 1. Pre-Migration Checklist
- [ ] Complete Azure Migrate agentless discovery & 14-day dependency mapping.
- [ ] Confirm target Landing Zone subnets, NSGs, UDRs, and Private Endpoints are provisioned.
- [ ] Lower DNS record TTL to 60 seconds 48 hours prior to cutover.
- [ ] Verify backup snapshot on source VM/database and confirm Azure Migrate replication health = `Protected`.
- [ ] Execute Test Migration into isolated bubble VNet and obtain UAT sign-off.
- [ ] Confirm Go/No-Go sign-off from Application Owner, Security, and Network Ops.

## 2. During-Migration Checklist
- [ ] Announce maintenance window start and place monitoring alerts into planned maintenance suppression.
- [ ] Quiesce application writes / stop source services to guarantee crash/app-consistent final sync.
- [ ] Trigger final delta replication and execute Azure Migrate Cutover (`Shut down source machines = Yes`).
- [ ] Verify target Azure VM boot diagnostics, private IP assignment, and Managed Identity attachment.
- [ ] Update DNS records / Traffic Manager / Azure Front Door backend pool to Azure target IP.
- [ ] Execute `scripts/validate-network-and-health.ps1` against all cutover endpoints.

## 3. Post-Migration Checklist
- [ ] Confirm Azure Monitor agent, Log Analytics workspace onboarding, and Azure Backup policy enrollment.
- [ ] Verify end-to-end functional smoke tests and synthetic HTTP/DB transaction checks.
- [ ] Validate RBAC, NSG flow logs, and Key Vault secret retrieval.
- [ ] Keep source on-prem VMs powered off (not deleted) for 7-14 day hypercare rollback window.
- [ ] Decommission legacy on-prem workloads after hypercare sign-off and update CMDB.
