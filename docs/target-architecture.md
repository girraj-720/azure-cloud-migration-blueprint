# On-Premises to Azure Target Architecture Design

## 1. Connectivity & Hybrid Networking
- **Primary Link:** Azure ExpressRoute (redundant circuits) terminating in the Hub `GatewaySubnet` for predictable throughput and low latency.
- **Failover Link:** Site-to-Site IPsec VPN backup over public internet with BGP route preference.
- **DNS Resolution:** Azure Private DNS Resolver in the Hub VNet forwarding on-premises conditional zones and resolving Azure Private Endpoints.

## 2. Replication & Migration Tooling
- **IaaS / VMware / Hyper-V:** Azure Migrate Appliance for agentless discovery, dependency visualization, right-sizing, and delta replication.
- **Databases:** Azure Database Migration Service (DMS) for online/offline cutover to Azure SQL / PostgreSQL Flexible Server.
- **Containers / Modernization:** Azure Container Apps / AKS for workloads classified under Replatform or Refactor.

## 3. Target Landing Zone Alignment
All migrated workloads land inside pre-provisioned **Spoke VNets** governed by Azure Policy, protected by NSGs and Azure Firewall, and backed by Key Vault and Azure Monitor.
