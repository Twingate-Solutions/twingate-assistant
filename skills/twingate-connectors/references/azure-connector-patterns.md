<!-- manual-reference: do-not-overwrite -->

# Azure Connector Deployment Patterns

Reference for the `twingate-connectors` skill. Contains complete Terraform modules
for deploying Twingate connectors on Azure (ACI, Azure VMs, AKS).

---

## Twingate Resources (All Azure Deployment Types)

```hcl
resource "twingate_remote_network" "azure_vnet" {
  name     = "Azure Production VNet"
  location = "AZURE"
}

resource "twingate_connector" "connector_1" {
  remote_network_id = twingate_remote_network.azure_vnet.id
  name              = "azure-connector-1"
}

resource "twingate_connector_tokens" "connector_1" {
  connector_id = twingate_connector.connector_1.id
}

resource "twingate_connector" "connector_2" {
  remote_network_id = twingate_remote_network.azure_vnet.id
  name              = "azure-connector-2"
}

resource "twingate_connector_tokens" "connector_2" {
  connector_id = twingate_connector.connector_2.id
}
```

---

## ACI Module (Single Direct-Injection Pattern)

Tokens are passed directly as `secure_environment_variables`, sourced from the
`twingate_connector_tokens` resource. This is the primary ACI deployment pattern.

```hcl
resource "azurerm_resource_group" "twingate" {
  name     = "rg-twingate-connectors"
  location = var.location
}

resource "azurerm_container_group" "connector_1" {
  name                = "twingate-connector-1"
  location            = azurerm_resource_group.twingate.location
  resource_group_name = azurerm_resource_group.twingate.name
  os_type             = "Linux"
  restart_policy      = "Always"
  ip_address_type     = "Private"
  subnet_ids          = [var.connector_subnet_id] # delegated to Microsoft.ContainerInstance/containerGroups

  container {
    name   = "twingate-connector"
    image  = "twingate/connector:1"
    cpu    = "0.5"
    memory = "0.5"

    environment_variables = {
      TWINGATE_NETWORK          = var.twingate_network
      TWINGATE_TIMESTAMP_FORMAT = "2"
      TWINGATE_LABEL_DEPLOYED_BY = "terraform"
    }

    secure_environment_variables = {
      TWINGATE_ACCESS_TOKEN  = twingate_connector_tokens.connector_1.access_token
      TWINGATE_REFRESH_TOKEN = twingate_connector_tokens.connector_1.refresh_token
    }
  }
}

# Deploy connector_2 as a second azurerm_container_group in a different zone, in a subnet of the same VNet
```

**Key Vault token storage** is an optional additive step if you want tokens stored for
audit or rotation tracking, but the ACI container group always injects them directly
via `secure_environment_variables` — the two approaches are not mutually exclusive.

**VNet integration is required to reach private Resources.** Use a dedicated subnet delegated to
`Microsoft.ContainerInstance/containerGroups`. Without it the Connector runs outside the VNet. Add
Docker Hub credentials (`image_registry_credential`) to avoid pull rate limits.

---

## Azure VM Alternative

For customers who prefer full VM control or have compliance requirements around
container orchestration. Assign a system-assigned Managed Identity with
`Key Vault Secrets User` on the Key Vault containing connector tokens, then use
a cloud-init or custom script extension to fetch tokens at boot:

```bash
#!/bin/bash
ACCESS_TOKEN=$(az keyvault secret show \
  --vault-name <vault-name> \
  --name twingate-connector-1-access-token \
  --query value -o tsv)
REFRESH_TOKEN=$(az keyvault secret show \
  --vault-name <vault-name> \
  --name twingate-connector-1-refresh-token \
  --query value -o tsv)

docker run -d \
  --name twingate-connector \
  -e TWINGATE_NETWORK="<tenant>" \
  -e TWINGATE_ACCESS_TOKEN="$ACCESS_TOKEN" \
  -e TWINGATE_REFRESH_TOKEN="$REFRESH_TOKEN" \
  -e TWINGATE_TIMESTAMP_FORMAT=2 \
  -e TWINGATE_LABEL_DEPLOYED_BY=azure-vm \
  --restart unless-stopped \
  twingate/connector:1
```

Deploy two VMs in different Availability Zones (`zones = ["1"]` and `zones = ["2"]`),
each with its own Managed Identity and token pair.

---

## AKS Helm Alternative

```bash
helm repo add twingate https://twingate.github.io/helm-charts
helm repo update

helm install twingate-connector-1 twingate/connector \
  --set connector.network="<tenant>" \
  --set connector.accessToken="<access-token>" \
  --set connector.refreshToken="<refresh-token>"
```

For production: use the External Secrets Operator to sync tokens from Azure Key Vault
into Kubernetes Secrets. Deploy two Helm releases with separate token pairs and configure
pod anti-affinity to spread across nodes in different zones
(`topology.kubernetes.io/zone`).

---

## Entra ID Integration

See `skills/twingate-identity/references/entra-id-configuration.md`.
