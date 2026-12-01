module "resource_group" {
  source = "../../modules/resource-group"

  name     = "rg-${var.project_name}-ai-${var.environment}"
  location = var.location
  tags     = local.tags
}

module "ai_foundry" {
  source = "../../modules/ai-foundry"

  name                = "aif-southhalt-dev"
  project_name        = "aip-southhalt-contact-center-dev"
  resource_group_name = module.resource_group.name
  location            = var.location

  model_name          = "gpt-4.1-mini"
  model_version       = "2025-04-14"
  deployment_sku      = "GlobalStandard"
  deployment_capacity = 1

  tags = {
    Project     = "South Halt Agentic AI"
    Environment = "dev"
    ManagedBy   = "Terraform"
    CostCenter  = "Learning"
    DataType    = "Synthetic"
  }
}