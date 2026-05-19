param(
    [string]$ResourceGroup = "rg-taskadherence-demo",
    [string]$Location = "eastus"
)

# Create resource group
az group create --name $ResourceGroup --location $Location

# Deploy Bicep template
az deployment group create `
    --resource-group $ResourceGroup `
    --template-file ./main.bicep `
    --parameters ./main.bicepparam

# Get outputs
$deployment = az deployment group show `
    --resource-group $ResourceGroup `
    --name main `
    --query properties.outputs -o json | ConvertFrom-Json

$endpoint = $deployment.endpoint.value
$resourceName = $deployment.resourceName.value

# Get the key
$key = az cognitiveservices account keys list `
    --resource-group $ResourceGroup `
    --name $resourceName `
    --query key1 -o tsv

Write-Host "`n=== Configuration ===" -ForegroundColor Green
Write-Host "CONTENT_SAFETY_ENDPOINT=$endpoint"
Write-Host "CONTENT_SAFETY_KEY=$key"
Write-Host "`nAdd these to your .env file in the app/ directory" -ForegroundColor Yellow
