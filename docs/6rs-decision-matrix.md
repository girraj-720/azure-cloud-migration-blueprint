# Migration Strategy Decision Matrix (6Rs Framework)

| Strategy | Trigger Criteria | Azure Target Service | Complexity | Relative Timeline |
| --- | --- | --- | --- | --- |
| **Rehost** (Lift & Shift) | Legacy OS/app needing rapid datacenter exit; minimal code change | Azure Virtual Machines (Azure Migrate) | Low | Fast (Wave 1-2) |
| **Replatform** (Lift & Optimize) | App benefits from managed runtime/DB without full rewrite | App Service, AKS, Azure SQL Managed Instance | Medium | Moderate (Wave 2-3) |
| **Refactor** (Re-architect) | High-growth / cloud-native scaling or microservices need | AKS, Azure Container Apps, Azure Functions, PaaS DB | High | Longer (Wave 3-4) |
| **Repurchase** (Drop & Shop) | Commodity COTS software with viable SaaS replacement | SaaS (Microsoft 365, Dynamics 365, etc.) | Low-Medium | Moderate |
| **Retire** | Decommissioned, duplicate, or unused workloads (<5% utilization) | Decommission & archive snapshots to Blob Archive | Low | Wave 0-1 |
| **Retain** | Hard regulatory, latency, or hardware dependency keeping workload on-prem | On-Premises / Azure Arc hybrid governance | Low | Out of migration scope |
