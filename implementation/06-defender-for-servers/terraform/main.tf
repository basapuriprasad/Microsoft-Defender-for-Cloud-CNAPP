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

resource "azapi_resource" "servers" {
  count     = var.enable_approved_plan ? 1 : 0
  type      = "Microsoft.Security/pricings@2024-01-01"
  name      = "VirtualMachines"
  parent_id = "/subscriptions/${var.subscription_id}"

  body = {
    properties = {
      pricingTier = "Standard"
      subPlan     = var.server_plan
      extensions  = var.approved_extensions
    }
  }

  lifecycle {
    prevent_destroy = true
    precondition {
      condition = try(
        var.server_plan == "P1" ||
        length([for extension in var.approved_extensions : extension if extension.name == "AgentlessVmScanning"]) == 1,
        false
      )
      error_message = "P2 requires an explicit reviewed agentless scanning setting."
    }
  }
}
