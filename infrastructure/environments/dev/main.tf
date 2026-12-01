module "resource_group" {
  source = "../../modules/resource-group"

  name     = "rg-${var.project_name}-ai-${var.environment}"
  location = var.location
  tags     = local.tags
}