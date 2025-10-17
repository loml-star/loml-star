# Power Automate: Power BI to Email Setup Guide

This guide will help you create an automated flow to extract data from Power BI, transform it, and send it as a formatted HTML table via email.

## Prerequisites

1. **Power BI Account** with access to:
   - A workspace containing your dataset
   - Appropriate read permissions on the dataset
   
2. **Office 365 Account** with:
   - Email sending capabilities
   - Power Automate license (included in most Office 365 plans)

3. **Power Automate Access**:
   - Sign in to [Power Automate](https://make.powerautomate.com)

## Step-by-Step Setup

### Step 1: Create a New Flow

1. Go to Power Automate portal
2. Click on **"Create"** → **"Automated cloud flow"** or **"Scheduled cloud flow"**
3. Name your flow: "Power BI Data to Email Report"
4. Choose trigger:
   - **Scheduled**: Use "Recurrence" (recommended for daily/weekly reports)
   - **Manual**: Use "Manually trigger a flow" (for on-demand reports)

### Step 2: Add Power BI Connection

#### Action 1: Run a Query Against a Dataset (Power BI)

1. Click **"+ New step"**
2. Search for **"Power BI"**
3. Select **"Run a query against a dataset"**
4. Configure:
   - **Workspace**: Select your Power BI workspace
   - **Dataset**: Select your dataset
   - **Query**: Enter DAX query (examples below)

**Example DAX Queries:**

```dax
// Get all data from a table
EVALUATE 'Sales'

// Get top 100 rows
EVALUATE TOPN(100, 'Sales')

// Filter data by date
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= DATE(2025, 1, 1)
)

// Get aggregated data
EVALUATE 
SUMMARIZE(
    'Sales',
    'Product'[Category],
    "TotalSales", SUM('Sales'[Amount]),
    "AvgSales", AVERAGE('Sales'[Amount])
)

// Custom query with multiple filters
EVALUATE 
FILTER(
    'Sales',
    AND(
        'Sales'[Date] >= DATE(2025, 1, 1),
        'Sales'[Amount] > 1000
    )
)
```

### Step 3: Parse the JSON Response

#### Action 2: Parse JSON

1. Add **"Parse JSON"** action
2. **Content**: Use dynamic content
   ```
   body('Run_a_query_against_a_dataset')?['results']?[0]?['tables']?[0]?['rows']
   ```
3. **Schema**: Click "Use sample payload" and paste sample data, or use this template:

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "Column1[Value]": {
        "type": "string"
      },
      "Column2[Value]": {
        "type": "number"
      },
      "Column3[Value]": {
        "type": "string"
      }
    }
  }
}
```

### Step 4: Transform the Data

#### Action 3: Select (Data Operations)

1. Add **"Select"** action (under Data Operations)
2. **From**: Use output from Parse JSON
3. **Map**: Transform your data

**Transformation Examples:**

| Input Field | Output Field | Expression | Purpose |
|-------------|--------------|------------|---------|
| `item()?['Sales[Value]']` | Sales | `formatNumber(item()?['Sales[Value]'], 'C2')` | Format as currency |
| `item()?['Date[Value]']` | Date | `formatDateTime(item()?['Date[Value]'], 'yyyy-MM-dd')` | Format date |
| `item()?['Amount[Value]']` | Status | `if(greater(item()?['Amount[Value]'], 1000), 'High', 'Low')` | Conditional logic |
| `item()?['Product[Value]']` | Product | `toUpper(item()?['Product[Value]'])` | Convert to uppercase |
| `item()?['Value[Value]']` | Percentage | `concat(formatNumber(mul(item()?['Value[Value]'], 100), '0.00'), '%')` | Convert to percentage |

**Common Transformation Expressions:**

```javascript
// Currency formatting
formatNumber(item()?['Sales[Value]'], 'C2')

// Date formatting
formatDateTime(item()?['Date[Value]'], 'yyyy-MM-dd')
formatDateTime(item()?['Date[Value]'], 'dd/MM/yyyy')
formatDateTime(item()?['Date[Value]'], 'MMMM dd, yyyy')

// Conditional logic
if(greater(item()?['Sales[Value]'], 10000), 'Excellent', 
   if(greater(item()?['Sales[Value]'], 5000), 'Good', 'Fair'))

// String concatenation
concat(item()?['FirstName[Value]'], ' ', item()?['LastName[Value]'])

// Number formatting
formatNumber(item()?['Value[Value]'], '0.00')
formatNumber(item()?['Value[Value]'], 'N0')  // No decimals with thousand separators

// Percentage
concat(formatNumber(mul(item()?['Value[Value]'], 100), '0.00'), '%')

// Text manipulation
toUpper(item()?['Text[Value]'])
toLower(item()?['Text[Value]'])
substring(item()?['Text[Value]'], 0, 10)
```

### Step 5: Create HTML Table

#### Action 4: Create HTML Table

1. Add **"Create HTML table"** action
2. **From**: Use output from Select action
3. **Columns**: Set to "Automatic" or customize headers

**For Custom Headers:**
- Switch to "Custom" mode
- Add each column with custom header names

### Step 6: Style the Email (Optional but Recommended)

#### Action 5: Compose (for HTML Styling)

1. Add **"Compose"** action
2. Add this styled HTML template:

```html
<html>
<head>
<style>
    body {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        background-color: #f5f5f5;
        padding: 20px;
    }
    .container {
        background-color: white;
        border-radius: 8px;
        padding: 30px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        max-width: 1000px;
        margin: 0 auto;
    }
    h2 {
        color: #0078D4;
        border-bottom: 3px solid #0078D4;
        padding-bottom: 10px;
    }
    table {
        border-collapse: collapse;
        width: 100%;
        margin-top: 20px;
        font-size: 14px;
    }
    th {
        background-color: #0078D4;
        color: white;
        padding: 12px;
        text-align: left;
        font-weight: bold;
        border: 1px solid #0066B8;
    }
    td {
        padding: 10px;
        border: 1px solid #ddd;
    }
    tr:nth-child(even) {
        background-color: #f8f9fa;
    }
    tr:hover {
        background-color: #e7f3ff;
        transition: background-color 0.3s;
    }
    .summary {
        background-color: #e7f3ff;
        padding: 15px;
        border-radius: 5px;
        margin: 20px 0;
    }
    .footer {
        margin-top: 30px;
        padding-top: 20px;
        border-top: 1px solid #ddd;
        color: #666;
        font-size: 12px;
        text-align: center;
    }
</style>
</head>
<body>
<div class="container">
    <h2>📊 Power BI Data Report</h2>
    
    <div class="summary">
        <strong>Report Date:</strong> @{formatDateTime(utcNow(), 'MMMM dd, yyyy')}<br/>
        <strong>Report Time:</strong> @{formatDateTime(utcNow(), 'HH:mm:ss')} UTC<br/>
        <strong>Total Records:</strong> @{length(body('Select'))}<br/>
    </div>
    
    @{body('Create_HTML_table')}
    
    <div class="footer">
        This report was automatically generated by Power Automate.<br/>
        Data source: Power BI | Generated at @{formatDateTime(utcNow(), 'yyyy-MM-dd HH:mm:ss')} UTC
    </div>
</div>
</body>
</html>
```

### Step 7: Send Email

#### Action 6: Send an Email (V2) - Office 365 Outlook

1. Add **"Send an email (V2)"** action
2. Configure:
   - **To**: Enter recipient email(s) - separate multiple with semicolon
   - **CC**: (Optional) Add CC recipients
   - **Subject**: 
     ```
     Power BI Report - @{formatDateTime(utcNow(), 'yyyy-MM-dd')}
     ```
   - **Body**: Insert output from Compose action (Step 6) or directly use the Create HTML table output
   - **Importance**: Choose Normal, High, or Low
   - Click **"Show advanced options"**
   - Set **"Is HTML"**: Yes

## Step 8: Test Your Flow

1. Click **"Save"** to save your flow
2. Click **"Test"** → **"Manually"** → **"Test"**
3. If using scheduled trigger, click **"Run"** to test immediately
4. Check each action for success ✅
5. Verify email received with properly formatted table

## Troubleshooting

### Common Issues and Solutions

#### Issue 1: "Invalid Query" Error
**Solution**: Check your DAX query syntax
- Ensure table/column names are correct
- Use single quotes for table names with spaces: `'Sales Data'`
- Use square brackets for column names: `[Column Name]`

#### Issue 2: Parse JSON Fails
**Solution**: 
- Run the flow once and copy actual output from Power BI action
- Use "Generate from sample" in Parse JSON with actual data
- Ensure the path to rows is correct

#### Issue 3: Empty Email or No Table
**Solution**:
- Check if Power BI query returns data
- Verify Select action has proper mappings
- Ensure "Is HTML" is set to Yes in email action

#### Issue 4: Formatting Issues
**Solution**:
- Check expression syntax in Select action
- Use `?` for null-safe navigation: `item()?['Field[Value]']`
- Test expressions individually

#### Issue 5: Permission Denied
**Solution**:
- Ensure you have Power BI workspace access
- Reconnect Power BI connection in Power Automate
- Check dataset permissions

## Advanced Configurations

### 1. Add Conditional Formatting in Email

Use this expression in the email body to highlight rows:

```html
<tr style="background-color: @{if(greater(item()?['Sales'], 10000), '#90EE90', 'white')};">
```

### 2. Add Charts (Using Power BI Embed)

Include Power BI visuals in email using export feature:
1. Add "Export to File for Power BI Report" action
2. Get file content
3. Attach to email or embed image

### 3. Send to Multiple Recipients Dynamically

Use SharePoint list or Excel table to maintain recipient list:
1. Add "Get items" action from SharePoint/Excel
2. Use "Apply to each" to send to multiple recipients

### 4. Add Data Filters Based on Recipients

```javascript
// Filter data for specific user
EVALUATE 
FILTER(
    'Sales',
    'Sales'[SalesRep] = "@{triggerBody()?['EmailRecipient']}"
)
```

### 5. Attach Data as Excel File

1. Add "Create CSV table" action instead of HTML table
2. Add "Create file" action (OneDrive/SharePoint)
3. Attach file to email

## Best Practices

1. **Scheduling**:
   - Schedule during off-peak hours
   - Consider timezone of recipients
   - Avoid too frequent runs (respect API limits)

2. **Performance**:
   - Limit data rows (use TOP N in DAX)
   - Use Power BI aggregations when possible
   - Cache results if sending to multiple recipients

3. **Error Handling**:
   - Add "Scope" actions around critical steps
   - Configure "run after" settings for error paths
   - Send notification email if flow fails

4. **Security**:
   - Use parameters for sensitive values
   - Limit access to flow editing
   - Use environment variables for different environments

5. **Maintenance**:
   - Document your DAX queries
   - Keep transformation logic simple
   - Test after any Power BI schema changes

## Example Use Cases

### Use Case 1: Daily Sales Report
- **Schedule**: Daily at 9 AM
- **Data**: Previous day sales
- **Transform**: Format currency, calculate totals
- **Recipients**: Sales team

### Use Case 2: Weekly Performance Dashboard
- **Schedule**: Monday 8 AM
- **Data**: Previous week metrics
- **Transform**: Calculate KPIs, add status indicators
- **Recipients**: Management team

### Use Case 3: Exception Report
- **Trigger**: Recurrence every 4 hours
- **Data**: Items below threshold
- **Transform**: Filter, sort by severity
- **Recipients**: Operations team

### Use Case 4: Monthly Executive Summary
- **Schedule**: 1st of month, 7 AM
- **Data**: Previous month aggregates
- **Transform**: Calculate trends, format percentages
- **Recipients**: Executives

## Additional Resources

- [Power Automate Documentation](https://docs.microsoft.com/en-us/power-automate/)
- [Power BI REST API](https://docs.microsoft.com/en-us/rest/api/power-bi/)
- [DAX Reference](https://dax.guide/)
- [Power Automate Expression Reference](https://docs.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference)

## Support

For issues or questions:
- Check Power Automate run history for detailed errors
- Review Power BI query in Power BI Desktop first
- Test expressions in Compose actions before using in email
- Use the Power Automate community forums

---

**Created**: 2025-10-17  
**Last Updated**: 2025-10-17  
**Version**: 1.0
