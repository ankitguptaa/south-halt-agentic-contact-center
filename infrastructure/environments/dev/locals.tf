locals {
  name_prefix = "${var.project_name}-${var.environment}"

  tags = {
    Project     = "South Halt Agentic AI"
    Environment = var.environment
    ManagedBy   = "Terraform"
    Purpose     = "AI Architecture PoC"
    CostCenter  = "Learning"
    DataType    = "Synthetic"
  }
}