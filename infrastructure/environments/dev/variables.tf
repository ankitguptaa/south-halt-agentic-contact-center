variable "subscription_id" {
  description = "Azure subscription ID"
  type        = string
}

variable "location" {
  description = "Azure deployment region"
  type        = string
  default     = "eastus2"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "southhalt"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}