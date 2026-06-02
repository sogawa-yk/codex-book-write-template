variable "environment" {
  type        = string
  description = "Deployment environment name."

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "environment must be one of dev, staging, or prod."
  }
}

locals {
  name_prefix = "book-${var.environment}"
}

output "name_prefix" {
  value = local.name_prefix
}
