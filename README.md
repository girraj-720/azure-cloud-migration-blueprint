# Azure Cloud Migration & Enterprise Architecture Blueprint

[![Framework](https://img.shields.io/badge/Framework-Microsoft%20CAF%20%7C%206Rs-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](./docs/6rs-decision-matrix.md)
[![Automation](https://img.shields.io/badge/Automation-Python%20%7C%20PowerShell-3776AB?style=for-the-badge&logo=python&logoColor=white)](./automation/inventory_discovery.py)
[![Resilience](https://img.shields.io/badge/BCDR-Cutover%20%26%20Rollback%20Runbooks-10B981?style=for-the-badge)](./runbooks/cutover-and-rollback-runbook.md)

End-to-end **Enterprise Cloud Migration Blueprint** covering discovery & inventory automation, dependency mapping, **6Rs decision matrix**, phased migration wave planning, on-premises to Azure target architecture, cutover/rollback runbooks, BCDR/BIA planning, and post-migration network/workload validation scripts.

---

## Migration Lifecycle & Target Architecture

```mermaid
flowchart LR
    ONPREM["On-Premises Datacenter<br/>VMware / Hyper-V / Physical"] -->|Azure Migrate Discovery| INV["Inventory & Dependency Mapping<br/>inventory_discovery.py"]
    INV --> SIXR["6Rs Decision Matrix & Wave Plan"]
    SIXR -->|ExpressRoute / S2S VPN| HUB["Azure Hub VNet<br/>Firewall + DNS + Bastion"]
    HUB --> SPOKE["Azure Workload Spokes<br/>App Tier + Data Tier + ASR DR"]
    SPOKE --> VAL["Cutover, Rollback & Health Validation<br/>validate-network-and-health.ps1"]
```

---

## Key Capabilities

- **Discovery & Dependency Automation:** Python assessment engine (`automation/inventory_discovery.py`) parsing workload inventories, mapping upstream/downstream dependencies, classifying workloads via the **6Rs Framework**, and generating wave plans.
- **6Rs Decision Matrix:** Structured disposition criteria across Rehost, Replatform, Refactor, Repurchase, Retire, and Retain.
- **Phased Wave Planning:** Pilot -> Non-Critical -> Business-Critical -> Core Shared Services wave sequencing.
- **Checklists & Cutover Runbooks:** Pre-migration, during-migration, and post-migration checklists alongside deterministic cutover & rollback procedures.
- **Risk Assessment & BCDR:** Business Impact Analysis (RTO/RPO tiers) and Azure Site Recovery / cross-region failover strategy.
- **Network & Health Validation:** PowerShell validator (`scripts/validate-network-and-health.ps1`) verifying DNS resolution, TCP port reachability, and HTTP application health endpoints with automated report export.

---

## Repository Structure

```text
azure-cloud-migration-blueprint/
├── .gitignore
├── README.md
├── automation/
│   ├── inventory_discovery.py
│   └── sample_inventory.json
├── checklists/
│   └── migration-checklists.md
├── docs/
│   ├── 6rs-decision-matrix.md
│   ├── risk-assessment-bia.md
│   ├── target-architecture.md
│   └── wave-planning-strategy.md
├── runbooks/
│   └── cutover-and-rollback-runbook.md
└── scripts/
    └── validate-network-and-health.ps1
```

---

## Quick Start

### 1. Run Workload Discovery & Wave Assessment
```bash
python automation/inventory_discovery.py --input automation/sample_inventory.json --output-dir reports
```

### 2. Validate Target Network Connectivity & App Health
```powershell
./scripts/validate-network-and-health.ps1 -TargetsFile ./automation/sample_inventory.json -ReportPath ./reports/validation-report.md
```
