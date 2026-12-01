output "resource_group_name" {
  value = module.resource_group.name
}

output "resource_group_id" {
  value = module.resource_group.id
}

output "location" {
  value = module.resource_group.location
}

output "foundry_account_name" {
  value = module.ai_foundry.foundry_account_name
}

output "foundry_project_id" {
  value = module.ai_foundry.project_id
}

output "foundry_project_endpoint" {
  value = module.ai_foundry.project_endpoint
}

output "model_deployment_name" {
  value = module.ai_foundry.model_deployment_name
}