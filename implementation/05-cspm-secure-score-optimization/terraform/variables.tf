variable "subscription_id" {
  type = string
  validation {
    condition     = can(regex("^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$", var.subscription_id))
    error_message = "Use the approved subscription UUID."
  }
}

variable "resource_group_name" {
  type = string
}

variable "enable_audit_pilot" {
  type    = bool
  default = false
}
