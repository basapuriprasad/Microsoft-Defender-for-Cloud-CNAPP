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
variable "pricing_path" {
  type = string
}
variable "pricing_sha256" {
  type = string
  validation {
    condition     = can(regex("^[a-f0-9]{64}$", var.pricing_sha256))
    error_message = "Supply the approved SHA-256."
  }
}
variable "enable_approved_plan" {
  type    = bool
  default = false
}
