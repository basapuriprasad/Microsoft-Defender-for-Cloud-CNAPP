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

resource "azapi_resource" "cspm" {
  count     = var.enable_paid_cspm ? 1 : 0
  type      = "Microsoft.Security/pricings@2024-01-01"
  name      = "CloudPosture"
  parent_id = "/subscriptions/${var.subscription_id}"

  body = {
    properties = {
      pricingTier = "Standard"
      extensions  = var.approved_extensions
    }
  }

  lifecycle {
    prevent_destroy = true
    precondition {
      condition     = length(var.approved_extensions) > 0
      error_message = "Review and supply explicit extension settings before enabling the paid plan."
    }
  }
}
