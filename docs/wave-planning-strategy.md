# Phased Migration Wave Planning & Execution Strategy

## Wave Sequencing Principles
1. **Dependency Affinity:** Tightly coupled app + database tiers move in the same wave to avoid cross-WAN latency penalties.
2. **Risk Progression:** Start with stateless/non-critical workloads to validate runbooks before scheduling Tier-1 production systems.
3. **Freeze & Rollback Windows:** Each wave defines an explicit change freeze, cutover window, and go/no-go rollback checkpoint.

## Standard 4-Wave Blueprint
| Wave | Scope | Selection Criteria | Validation Gate |
| --- | --- | --- | --- |
| **Wave 0 (Foundation)** | Azure Landing Zone, ExpressRoute/VPN, DNS, AD/Entra Connect | Platform prerequisites | Hub-Spoke connectivity & identity tests pass |
| **Wave 1 (Pilot / Non-Prod)** | Dev/Test apps & standalone utilities | Low business criticality, 0-1 dependencies | Replication health, cutover timing benchmark |
| **Wave 2 (Line-of-Business)** | Internal departmental apps & Replatform workloads | Moderate criticality, weekend cutover tolerance | Load test, security scan, UAT sign-off |
| **Wave 3 (Mission-Critical)** | Revenue/customer-facing Tier-1 workloads | High criticality, strict RTO/RPO | Dual-run verification, executive Go/No-Go |
