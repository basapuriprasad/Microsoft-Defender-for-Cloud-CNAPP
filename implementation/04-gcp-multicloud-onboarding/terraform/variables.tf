variable "subscription_id" {
  type = string
}
variable "tenant_id" {
  type = string
}
variable "resource_group" {
  type = string
}
variable "connector_name" {
  type = string
}
variable "location" {
  type = string
}
variable "project_id" {
  type = string
}
variable "project_number" {
  type = string
}
variable "connector_path" {
  type = string
}
variable "connector_sha256" {
  type = string
  validation {
    condition     = can(regex("^[a-f0-9]{64}$", var.connector_sha256))
    error_message = "Use the approved payload digest."
  }
}
variable "approved_offerings" {
  type    = set(string)
  default = ["CspmMonitorGcp"]
  validation {
    condition = alltrue([
      for offering in var.approved_offerings : contains(["CspmMonitorGcp", "DefenderCspmGcp", "DefenderForServersGcp", "DefenderForContainersGcp"], offering)
    ])
    error_message = "Only reviewed GCP offerings are supported."
  }
}
variable "deploy_approved_connector" {
  type    = bool
  default = false
}
