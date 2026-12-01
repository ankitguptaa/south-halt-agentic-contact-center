output "foundry_account_id" {
  value = azurerm_cognitive_account.foundry.id
}

output "foundry_account_name" {
  value = azurerm_cognitive_account.foundry.name
}

output "project_id" {
  value = azapi_resource.project.id
}

output "project_endpoint" {
  value = "https://${var.name}.services.ai.azure.com/api/projects/${var.project_name}"
}

output "model_deployment_name" {
  value = azurerm_cognitive_deployment.chat_model.name
}