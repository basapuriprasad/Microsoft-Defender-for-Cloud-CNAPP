terraform {
  required_version = ">= 1.10.0, < 2.0.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "4.39.0"
    }
  }
}

provider "azurerm" {
  features {}
  subscription_id                 = var.subscription_id
  resource_provider_registrations = "none"
}

data "azurerm_resource_group" "pilot" {
  count = var.enable_audit_pilot ? 1 : 0
  name  = var.resource_group_name
}

resource "azurerm_policy_definition" "storage_audit" {
  count        = var.enable_audit_pilot ? 1 : 0
  name         = "cnapp-pilot-storage-blob-public-audit"
  policy_type  = "Custom"
  mode         = "Indexed"
  display_name = "CNAPP pilot: audit storage accounts permitting anonymous blob access"
  policy_rule  = file("${path.module}/../policy/storage-public-blob-audit.json")
}

resource "azurerm_resource_group_policy_assignment" "pilot" {
  count                = var.enable_audit_pilot ? 1 : 0
  name                 = "cnapp-pilot-blob-audit"
  resource_group_id    = data.azurerm_resource_group.pilot[0].id
  policy_definition_id = azurerm_policy_definition.storage_audit[0].id
  display_name         = "CNAPP pilot: anonymous blob access audit"
  enforce              = false
}
