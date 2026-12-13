# Migration Risk Assessment, Business Impact Analysis & BCDR Plan

## 1. Business Impact Analysis (BIA) & Recovery Tiers
| Tier | Workload Classification | Target RTO | Target RPO | Azure BCDR Strategy |
| --- | --- | --- | --- | --- |
| **Tier 1** | Mission-Critical Production | <= 15 mins | <= 5 mins | Availability Zones + Azure Site Recovery (cross-region) + Geo-redundant DB |
| **Tier 2** | Business Important | <= 4 hours | <= 1 hour | Zone-redundant storage + Azure Backup + ASR warm standby |
| **Tier 3** | Non-Critical / Dev-Test | <= 24 hours | <= 24 hours | Standard LRS/GRS snapshots + automated IaC redeploy |

## 2. Migration Risk Register
| Risk ID | Risk Description | Likelihood | Impact | Mitigation & Control |
| --- | --- | --- | --- | --- |
| **R-01** | Undiscovered service dependency causes post-cutover outage | Medium | High | Run 14-day dependency mapping & TCP flow analysis before wave lock |
| **R-02** | Cutover exceeds maintenance window | Medium | High | Perform pre-cutover delta sync and test migration 72 hours prior |
| **R-03** | DNS TTL caching routes traffic to retired on-prem IP | High | Medium | Lower DNS TTL to 60s 48 hours before cutover |
| **R-04** | Bandwidth saturation during initial replication | Medium | Medium | Throttle Azure Migrate replication & schedule bulk seed off-peak |
