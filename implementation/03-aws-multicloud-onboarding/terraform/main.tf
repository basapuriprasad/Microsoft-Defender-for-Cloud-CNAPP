terraform {
  required_version = ">= 1.10.0, < 2.0.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region              = var.aws_region
  allowed_account_ids = [var.account_id]
}

resource "aws_cloudformation_stack" "defender" {
  count         = var.deploy_approved_stack ? 1 : 0
  name          = var.stack_name
  template_body = file(var.template_path)
  capabilities  = ["CAPABILITY_NAMED_IAM"]

  lifecycle {
    prevent_destroy = true
    precondition {
      condition     = filesha256(var.template_path) == var.template_sha256 && length(filebase64(var.template_path)) <= 68264
      error_message = "Template must match the approved digest and fit the direct template-body limit."
    }
  }
}
