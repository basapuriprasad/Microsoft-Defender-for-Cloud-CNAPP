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
  approved = var.enable_approved_plan ? jsondecode(file(var.pricing_path)) : null
}
resource "azapi_resource" "containers" {
  count     = var.enable_approved_plan ? 1 : 0
  type      = "Microsoft.Security/pricings@2024-01-01"
  name      = "Containers"
  parent_id = "/subscriptions/${var.subscription_id}"
  body      = { properties = local.approved.properties }

  lifecycle {
    prevent_destroy = true
    precondition {
      condition = try(
        filesha256(var.pricing_path) == var.pricing_sha256 &&
        local.approved.properties.pricingTier == "Standard" &&
        length(local.approved.properties.extensions) > 0 &&
        alltrue([for e in local.approved.properties.extensions : length(e.name) > 0 && contains(["True", "False"], e.isEnabled)]) &&
        length(distinct([for e in local.approved.properties.extensions : e.name])) == length(local.approved.properties.extensions),
        false
      )
      error_message = "Use a reviewed complete Standard pricing payload with explicit unique extension states and matching digest."
    }
  }
}
