# Power Automate: Power BI Data Extraction and Email Automation

## 🚀 Overview
This solution provides a complete Power Automate flow that extracts data from Power BI, transforms it, and sends it via email in a professionally formatted table. Perfect for automated reporting, data distribution, and business intelligence workflows.

## 📁 Files Included

| File | Description |
|------|-------------|
| `power-automate-flow.json` | Complete Power Automate flow definition |
| `data-transformation-examples.json` | DAX queries and Power Automate expressions for data transformation |
| `email-templates.html` | HTML email templates with various styling options |
| `setup-instructions.md` | Detailed setup and configuration guide |
| `sample-data.json` | Sample datasets and test scenarios |

## ✨ Features

- **🔗 Power BI Integration**: Direct connection to Power BI datasets via REST API
- **🔄 Data Transformation**: Flexible data filtering, aggregation, and formatting
- **📧 Professional Email**: HTML-formatted tables with multiple styling options
- **⚡ Automated Scheduling**: Run on-demand or on a recurring schedule
- **🛡️ Security**: Service Principal authentication with least privilege access
- **📊 Multiple Data Sources**: Support for various Power BI table structures
- **🎨 Customizable Templates**: Multiple email formatting options

## 🚀 Quick Start

### 1. Prerequisites
- Power BI Pro or Premium license
- Power Automate Premium license
- Office 365 account
- Azure AD permissions for Service Principal creation

### 2. Setup Steps
1. **Create Service Principal** in Azure AD
2. **Configure Power BI** workspace permissions
3. **Import Power Automate flow** from `power-automate-flow.json`
4. **Configure connections** (Power BI + Office 365)
5. **Test with sample data** from `sample-data.json`

### 3. Basic Usage
```json
{
  "GroupId": "your-workspace-id",
  "DatasetId": "your-dataset-id", 
  "TableName": "your-table-name",
  "EmailRecipients": "recipient@example.com",
  "EmailSubject": "Your Report Title"
}
```

## 📊 Data Transformation Examples

### Filter High-Value Sales
```dax
EVALUATE FILTER(SalesData, [SalesAmount] > 1000)
```

### Aggregate by Category
```dax
EVALUATE SUMMARIZE(SalesData, [Category], "TotalSales", SUM([SalesAmount]))
```

### Top N Records
```dax
EVALUATE TOPN(10, SalesData, [SalesAmount], DESC)
```

## 📧 Email Templates

### Basic Table
- Simple borders and headers
- Clean, professional appearance
- Compatible with all email clients

### Modern Styled Table
- Rounded corners and shadows
- Color-coded headers
- Enhanced visual hierarchy

### Zebra Striped Table
- Alternating row colors
- Improved readability
- Professional appearance

### Conditional Formatting
- Value-based highlighting
- Status indicators
- Data validation flags

## 🔧 Advanced Configuration

### Custom DAX Queries
Modify the Power BI action to use custom DAX queries for complex data transformations:

```json
{
  "queries": "[{\"query\": \"EVALUATE YOUR_CUSTOM_DAX_QUERY\"}]"
}
```

### Email Styling
Customize the HTML table styling in the Power Automate flow:

```html
<table style="border-collapse: collapse; width: 100%; font-family: Arial, sans-serif;">
  <!-- Your custom styling -->
</table>
```

### Conditional Logic
Add conditional formatting based on data values:

```javascript
if (greater(item()['Value'], 1000), 'highlight-high', 'normal')
```

## 🧪 Testing

### Test Scenarios
1. **Basic Extraction**: Extract all data without filters
2. **Filtered Data**: Test with specific criteria
3. **Aggregated Data**: Test grouping and calculations
4. **Large Datasets**: Performance testing with >1000 rows
5. **Email Delivery**: Test with multiple recipients

### Sample Data
Use the provided sample datasets in `sample-data.json`:
- Sales data with products, regions, and amounts
- Financial data with accounts and balances
- Various data types and formats

## 🔒 Security Considerations

- **Service Principal**: Use least privilege access
- **Data Classification**: Ensure compliance with data policies
- **Email Security**: Consider encryption for sensitive data
- **Access Control**: Regular permission reviews
- **Audit Logging**: Enable comprehensive logging

## 📈 Performance Optimization

- **Data Volume**: Limit to necessary columns/rows
- **Scheduling**: Run during off-peak hours
- **Caching**: Leverage Power BI caching
- **Incremental Updates**: Consider delta extraction

## 🛠️ Troubleshooting

### Common Issues
1. **Authentication Errors**: Check Service Principal permissions
2. **Data Access**: Verify workspace and dataset permissions
3. **Email Delivery**: Check Office 365 connection and recipients
4. **Performance**: Optimize DAX queries and data volume

### Debug Steps
1. Check Power Automate run history
2. Verify each action's input/output
3. Test connections individually
4. Use small datasets for initial testing

## 📚 Resources

- [Power Automate Documentation](https://docs.microsoft.com/en-us/power-automate/)
- [Power BI REST API](https://docs.microsoft.com/en-us/rest/api/power-bi/)
- [DAX Query Reference](https://docs.microsoft.com/en-us/dax/)
- [Power Platform Community](https://powerusers.microsoft.com/)

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this solution.

## 📄 License

This project is provided as-is for educational and business use. Please ensure compliance with your organization's policies and Microsoft's terms of service.

---

**Created by Zelin** - Business Analyst specializing in Power BI and data automation solutions.

For questions or support, contact: zelin.duan@edu.escp.eu