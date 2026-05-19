@description('Location for the Content Safety resource')
param location string = resourceGroup().location

@description('Name of the Content Safety resource')
param contentSafetyName string = 'cs-taskadherence-demo'

resource contentSafety 'Microsoft.CognitiveServices/accounts@2024-10-01' = {
  name: contentSafetyName
  location: location
  kind: 'ContentSafety'
  sku: {
    name: 'S0'
  }
  properties: {
    publicNetworkAccess: 'Enabled'
  }
}

output endpoint string = contentSafety.properties.endpoint
output resourceName string = contentSafety.name
