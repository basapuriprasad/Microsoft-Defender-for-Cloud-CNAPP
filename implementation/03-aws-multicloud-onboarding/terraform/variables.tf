variable "account_id" {
  type = string
  validation {
    condition     = can(regex("^[0-9]{12}$", var.account_id))
    error_message = "Use the approved AWS account ID."
  }
}
variable "aws_region" {
  type = string
}
variable "stack_name" {
  type = string
}
variable "template_path" {
  type = string
}
variable "template_sha256" {
  type = string
  validation {
    condition     = can(regex("^[a-f0-9]{64}$", var.template_sha256))
    error_message = "Use the approved lowercase SHA-256 digest."
  }
}
variable "deploy_approved_stack" {
  type    = bool
  default = false
}
