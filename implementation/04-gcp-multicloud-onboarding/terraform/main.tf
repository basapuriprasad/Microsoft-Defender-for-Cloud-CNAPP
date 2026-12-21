terraform {
  required_version = ">= 1.10.0, < 2.0.0"
  required_providers {
    azapi = {
      source  = "Azure/azapi"
      version = "2.5.0"
    }
  }
}
provider "azapi" {
  subscription_id = var.subscription_id
  tenant_id       = var.tenant_id
}
locals {
  config = var.deploy_approved_connector ? jsondecode(file(var.connector_path)) : null
}
resource "azapi_resource" "gcp" {
  count     = var.deploy_approved_connector ? 1 : 0
  type      = "Microsoft.Security/securityConnectors@2024-03-01-preview"
  name      = var.connector_name
  parent_id = "/subscriptions/${var.subscription_id}/resourceGroups/${var.resource_group}"
  location  = var.location
  body      = { properties = local.config.properties }

  lifecycle {
    prevent_destroy = true
    precondition {
      condition = try(
        filesha256(var.connector_path) == var.connector_sha256 &&
        local.config.properties.environmentName == "GCP" &&
        local.config.properties.hierarchyIdentifier == var.project_number &&
        local.config.properties.environmentData.environmentType == "GcpProject" &&
        local.config.properties.environmentData.projectDetails.projectNumber == var.project_number &&
        local.config.properties.environmentData.projectDetails.projectId == var.project_id &&
        try(local.config.properties.environmentData.organizationalData, null) == null &&
        contains([4, 6, 12, 24], local.config.properties.environmentData.scanInterval) &&
        contains(var.approved_offerings, "CspmMonitorGcp") &&
        length(local.config.properties.offerings) == length(var.approved_offerings) &&
        toset([for item in local.config.properties.offerings : item.offeringType]) == var.approved_offerings,
        false
      )
      error_message = "Connector payload, exact digest, scope and approved offerings must match."
    }
  }
}
