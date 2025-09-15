import requests
import json

# Replace with your token retrieval logic
# For example, using a login mutation to get a JWT token
# or getting it from your API provider's dashboard
TOKEN = "eyJraWQiOiJhcC1zb3V0aGVhc3QtMS1wcm9kLTAiLCJhbGciOiJFUzI1NiJ9.eyJzdWIiOiJqaXJheXUubG9AYWVyb3RoYWkuY28udGgiLCJpc3MiOiJhdXRobi1hcC1zb3V0aGVhc3QtMS1wcm9kIiwiZGVwbG95bWVudF9pZCI6IjIzMTUiLCJ0eXBlIjoidXNlciIsImV4cCI6MTc1ODk1ODAzNSwiaWF0IjoxNzU2MzY2MDM1LCJqdGkiOiJjNGYyYmNiNy02ZTk5LTQ1MTUtYjFlMi1lODRiMTMwMjI5NTAifQ.L9o1lindPRslgw8K6Z-zzfMb1mlublgPLpoETrhNPVfXDqIF1iNVTz8L3ooqbe2xZaG7SSTVEPUk6B5hFmU-Bg"

# Define the GraphQL endpoint and the token
api_url = "https://apse1-2002.sentinelone.net/web/api/v2.1/unifiedalerts/graphql"
headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
}

# Define your GraphQL query
query = """
    query GetCriticalEDRAlerts {
  alerts(filters: [
    {
      fieldId: "severity",
      stringEqual: {
        value: "CRITICAL"
      }
    },
    {
     fieldId: "status",
     stringEqual: {
        value: "NEW"
     }
    },
    {
      fieldId: "detectionProduct",
      stringIn: {
        values: ["EDR"]
      }
    }
  ]) {
    
    totalCount
  }
}
"""

# Package the query in a JSON payload
data = {"query": query}

try:
    # Make the POST request to the GraphQL API
    response = requests.post(api_url, headers=headers, data=json.dumps(data))
    response.raise_for_status() # Raises an HTTPError for bad responses (4xx or 5xx)

    # Parse and print the JSON response
    result = response.json()
    print(json.dumps(result['data']['alerts']['totalCount'], indent=2))

except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")