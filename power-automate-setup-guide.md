# Power Automate: Power BI Data to Email Flow

This guide will help you set up a Power Automate flow that:
1. **Retrieves data** from a Power BI dataset
2. **Transforms the data** into a readable format
3. **Sends a formatted email** with the data as an HTML table

## Prerequisites

### 1. Power BI Setup
- Power BI Pro or Premium license
- Access to a Power BI workspace with datasets
- Power BI dataset with the data you want to extract

### 2. Azure App Registration (for API Access)
- Azure Active Directory access
- App registration with Power BI API permissions
- Client ID and Client Secret

### 3. Power Automate License
- Power Automate license (included with many Microsoft 365 plans)
- Access to create flows

## Setup Instructions

### Step 1: Create Azure App Registration

1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to **Azure Active Directory** > **App registrations**
3. Click **New registration**
4. Fill in the details:
   - **Name**: PowerBI-PowerAutomate-Integration
   - **Supported account types**: Accounts in this organizational directory only
   - **Redirect URI**: Leave blank
5. Click **Register**

### Step 2: Configure API Permissions

1. In your app registration, go to **API permissions**
2. Click **Add a permission**
3. Select **Power BI Service**
4. Choose **Application permissions**
5. Add these permissions:
   - `Dataset.Read.All`
   - `Workspace.Read.All`
6. Click **Grant admin consent**

### Step 3: Create Client Secret

1. Go to **Certificates & secrets**
2. Click **New client secret**
3. Add description and set expiration
4. **Copy the secret value** (you won't see it again!)

### Step 4: Get Power BI Information

1. Open [Power BI Service](https://app.powerbi.com)
2. Navigate to your workspace
3. Get the **Workspace ID** from the URL: `https://app.powerbi.com/groups/{WORKSPACE_ID}/...`
4. Go to your dataset settings
5. Get the **Dataset ID** from the URL or dataset properties

### Step 5: Import the Flow

#### Option A: Import JSON Definition
1. Download the `power-automate-powerbi-flow.json` file
2. Go to [Power Automate](https://flow.microsoft.com)
3. Click **My flows** > **Import** > **Import Package (Legacy)**
4. Upload the JSON file and configure connections

#### Option B: Create Manually Using Designer
1. Go to [Power Automate](https://flow.microsoft.com)
2. Click **Create** > **Automated cloud flow**
3. Follow the step-by-step configuration below

## Manual Flow Configuration

### Trigger: Recurrence
- **Frequency**: Day
- **Interval**: 1
- **Start time**: 09:00 AM (adjust as needed)
- **Time zone**: Your preferred timezone

### Action 1: Initialize Variables
Create these variables:
1. **CurrentDate** (String): `formatDateTime(utcNow(), 'yyyy-MM-dd')`
2. **HTMLTable** (String): Empty string

### Action 2: Get Access Token
- **Action**: HTTP
- **Method**: POST
- **URI**: `https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token`
- **Headers**: 
  - `Content-Type`: `application/x-www-form-urlencoded`
- **Body**: 
  ```
  client_id=YOUR_CLIENT_ID&client_secret=YOUR_CLIENT_SECRET&scope=https://analysis.windows.net/powerbi/api/.default&grant_type=client_credentials
  ```

### Action 3: Get Power BI Data
- **Action**: HTTP
- **Method**: POST
- **URI**: `https://api.powerbi.com/v1.0/myorg/groups/{WORKSPACE_ID}/datasets/{DATASET_ID}/executeQueries`
- **Headers**:
  - `Content-Type`: `application/json`
  - `Authorization`: `Bearer @{body('Get_Access_Token')?['access_token']}`
- **Body**:
  ```json
  {
    "queries": [
      {
        "query": "EVALUATE TOPN(100, 'YourTableName')"
      }
    ],
    "serializerSettings": {
      "includeNulls": true
    }
  }
  ```

### Action 4: Parse JSON
Parse the Power BI response to extract data structure.

### Action 5: Apply to Each (Data Transformation)
Loop through each row and build HTML table rows.

### Action 6: Send Email
- **Action**: Send an email (V2)
- **To**: Your recipient email(s)
- **Subject**: `Power BI Data Report - @{variables('CurrentDate')}`
- **Body**: Use the HTML template with the transformed data

## Customization Options

### 1. Modify DAX Query
Update the query in the "Get Power BI Data" action:
```dax
EVALUATE 
FILTER(
    'YourTableName',
    'YourTableName'[Date] >= TODAY() - 7
)
```

### 2. Data Transformation
Add custom logic in the "Apply to Each" loop:
- Format numbers: `formatNumber(item()?['Amount'], 'C')`
- Format dates: `formatDateTime(item()?['Date'], 'MM/dd/yyyy')`
- Conditional formatting based on values

### 3. Email Styling
Modify the HTML template in "Create HTML Email Body":
- Change colors and fonts
- Add charts or images
- Include summary statistics

### 4. Schedule Customization
Adjust the recurrence trigger:
- **Weekly**: Change frequency to "Week"
- **Monthly**: Change frequency to "Month"
- **Hourly**: Change frequency to "Hour"

## Troubleshooting

### Common Issues

1. **Authentication Errors**
   - Verify app registration permissions
   - Check client ID and secret
   - Ensure admin consent is granted

2. **Power BI API Errors**
   - Verify workspace and dataset IDs
   - Check DAX query syntax
   - Ensure dataset is published and accessible

3. **Email Formatting Issues**
   - Validate HTML syntax
   - Test with simple table first
   - Check for special characters in data

### Testing Tips

1. **Start Simple**: Begin with a basic query and minimal formatting
2. **Test Components**: Test each action individually
3. **Use Flow Checker**: Check for errors before saving
4. **Monitor Runs**: Review run history for debugging

## Security Best Practices

1. **Secure Credentials**: Store client secrets securely
2. **Least Privilege**: Grant minimum required permissions
3. **Regular Rotation**: Rotate client secrets periodically
4. **Monitor Access**: Review app registration usage logs

## Advanced Features

### 1. Dynamic Recipients
Use SharePoint list or Excel file to manage email recipients.

### 2. Conditional Logic
Add conditions to send emails only when certain criteria are met.

### 3. Multiple Datasets
Query multiple datasets and combine results.

### 4. Error Handling
Add try-catch logic and notification for failures.

### 5. Data Validation
Add checks for data quality before sending emails.

## Support and Resources

- [Power BI REST API Documentation](https://docs.microsoft.com/en-us/rest/api/power-bi/)
- [Power Automate Documentation](https://docs.microsoft.com/en-us/power-automate/)
- [DAX Reference](https://docs.microsoft.com/en-us/dax/)

---

**Note**: Replace all placeholder values (YOUR_CLIENT_ID, YOUR_WORKSPACE_ID, etc.) with your actual values before using the flow.