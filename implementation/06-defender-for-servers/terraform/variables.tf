variable "subscription_id" {
  type = string
  validation {
    condition     = can(regex("^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$", var.subscription_id))
    error_message = "Use an approved subscription UUID."
  }
}
variable "tenant_id" {
  type = string
}
variable "server_plan" {
  type    = string
  default = "P1"
  validation {
    condition     = contains(["P1", "P2"], var.server_plan)
    error_message = "Use P1 or P2."
  }
}
variable "enable_approved_plan" {
  type    = bool
  default = false
}
variable "approved_extensions" {
  description = "Explicit complete reviewed extension payload for the selected plan, including extra properties where applicable."
  type        = any
  default     = []
  validation {
    condition = try(
      alltrue([for item in var.approved_extensions : length(item.name) > 0 && contains(["True", "False"], item.isEnabled)]) &&
      length(distinct([for item in var.approved_extensions : item.name])) == length(var.approved_extensions),
      false
    )
    error_message = "Supply unique extension names and True/False string states."
  }
}
