# Power Automate: Power BI Data Extraction and Email Automation

## Overview
This solution provides a complete Power Automate flow that extracts data from Power BI, transforms it, and sends it via email in a formatted table.

## Prerequisites

### 1. Power BI Setup
- **Power BI Pro or Premium license** for accessing datasets via API
- **Power BI workspace** with datasets you want to extract
- **Service Principal** or **User account** with appropriate permissions

### 2. Power Automate Setup
- **Power Automate Premium license** (required for Power BI connector)
- **Office 365** account for email functionality
- **Power Platform** environment access

### 3. Required Permissions
- **Power BI**: Read access to datasets and workspaces
- **Office 365**: Send email permissions
- **Power Automate**: Flow creation and execution permissions

## Step-by-Step Setup

### Step 1: Create Power BI Service Principal (Recommended)
1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to **Azure Active Directory** > **App registrations**
3. Click **New registration**
4. Name: "Power BI Power Automate Integration"
5. Select **Accounts in this organizational directory only**
6. Click **Register**
7. Note down the **Application (client) ID** and **Directory (tenant) ID**
8. Go to **Certificates & secrets** > **New client secret**
9. Create a secret and note it down
10. Go to **API permissions** > **Add a permission** > **Power BI Service**
11. Select **Delegated permissions** and check:
    - `Dataset.Read.All`
    - `Report.Read.All`
    - `Workspace.Read.All`
12. Click **Add permissions** and **Grant admin consent**

### Step 2: Configure Power BI Workspace
1. Open **Power BI Service**
2. Navigate to your workspace
3. Go to **Settings** > **Workspace access**
4. Add your Service Principal with **Member** or **Admin** role
5. Note down the **Workspace ID** from the URL

### Step 3: Create Power Automate Flow

#### 3.1 Import the Flow
1. Open [Power Automate](https://flow.microsoft.com)
2. Click **My flows** > **Import**
3. Upload the `power-automate-flow.json` file
4. Click **Import**

#### 3.2 Configure Connections
1. **Power BI Connection**:
   - Click on the Power BI action
   - Select **Create new connection**
   - Choose **Service Principal** authentication
   - Enter:
     - Client ID (Application ID)
     - Client Secret
     - Tenant ID
   - Click **Create**

2. **Office 365 Connection**:
   - Click on the Office 365 action
   - Select **Create new connection**
   - Sign in with your Office 365 account
   - Grant necessary permissions

#### 3.3 Configure Flow Parameters
Update the flow with your specific parameters:
- **GroupId**: Your Power BI workspace ID
- **DatasetId**: The dataset ID you want to extract from
- **TableName**: The table name in your dataset
- **EmailRecipients**: Comma-separated email addresses
- **EmailSubject**: Subject line for the email

### Step 4: Test the Flow
1. Click **Test** on your flow
2. Select **Manual** trigger
3. Provide test parameters:
   ```json
   {
     "GroupId": "your-workspace-id",
     "DatasetId": "your-dataset-id",
     "TableName": "your-table-name",
     "EmailRecipients": "test@example.com",
     "EmailSubject": "Power BI Data Report"
   }
   ```
4. Click **Run flow**

## Advanced Configuration

### Custom Data Transformations
Use the examples in `data-transformation-examples.json` to customize your data transformations:

1. **Filtering Data**:
   ```json
   "dax_query": "EVALUATE FILTER(TableName, [ColumnName] > 100)"
   ```

2. **Aggregations**:
   ```json
   "dax_query": "EVALUATE SUMMARIZE(TableName, [GroupColumn], \"Total\", SUM([ValueColumn]))"
   ```

3. **Date Filtering**:
   ```json
   "dax_query": "EVALUATE FILTER(TableName, [DateColumn] >= DATE(2024, 1, 1))"
   ```

### Email Customization
Modify the email template in the flow to include:
- Company branding
- Custom CSS styling
- Additional context or analysis
- Charts or visualizations (as images)

### Scheduling
To run the flow automatically:
1. Change the trigger from **Manual** to **Recurrence**
2. Set your desired schedule (daily, weekly, etc.)
3. Configure the flow to run at specific times

## Troubleshooting

### Common Issues

1. **Authentication Errors**:
   - Verify Service Principal permissions
   - Check if admin consent was granted
   - Ensure correct tenant ID and client ID

2. **Data Access Errors**:
   - Verify workspace permissions
   - Check if dataset is accessible
   - Ensure table name is correct

3. **Email Delivery Issues**:
   - Check Office 365 connection
   - Verify recipient email addresses
   - Check spam/junk folders

### Debugging Steps
1. Use **Run history** to see detailed execution logs
2. Check each action's input/output data
3. Verify all connections are properly configured
4. Test with small datasets first

## Security Considerations

1. **Service Principal**: Use least privilege principle
2. **Data Sensitivity**: Ensure data classification compliance
3. **Email Security**: Consider encryption for sensitive data
4. **Access Control**: Regularly review permissions
5. **Audit Logging**: Enable Power BI audit logs

## Performance Optimization

1. **Data Volume**: Limit data extraction to necessary columns/rows
2. **Scheduling**: Run during off-peak hours
3. **Caching**: Use Power BI's caching features when possible
4. **Incremental Updates**: Consider delta data extraction

## Monitoring and Maintenance

1. **Flow Monitoring**: Set up alerts for flow failures
2. **Data Validation**: Implement data quality checks
3. **Regular Testing**: Test flows after Power BI updates
4. **Documentation**: Keep configuration documentation updated

## Support and Resources

- [Power Automate Documentation](https://docs.microsoft.com/en-us/power-automate/)
- [Power BI REST API Reference](https://docs.microsoft.com/en-us/rest/api/power-bi/)
- [Power Platform Community](https://powerusers.microsoft.com/t5/Power-Platform-Community/ct-p/PowerPlatform1)