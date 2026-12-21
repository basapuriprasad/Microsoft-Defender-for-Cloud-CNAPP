variable "subscription_id" {
  type = string
  validation {
    condition     = can(regex("^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$", var.subscription_id))
    error_message = "Supply an approved subscription UUID."
  }
}

variable "tenant_id" {
  type = string
  validation {
    condition     = can(regex("^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$", var.tenant_id))
    error_message = "Supply an approved tenant UUID."
  }
}

variable "enable_paid_cspm" {
  type    = bool
  default = false
}

variable "approved_extensions" {
  description = "Explicit extension states from the approved change; preserve additional properties where needed."
  type        = any
  default     = []
  validation {
    condition = can(tolist(var.approved_extensions)) && try(alltrue([
      for item in var.approved_extensions : contains(["True", "False"], item.isEnabled) && length(item.name) > 0
    ]) && length(distinct([for item in var.approved_extensions : item.name])) == length(var.approved_extensions), false)
    error_message = "Use unique named extensions and string states True or False."
  }
}
