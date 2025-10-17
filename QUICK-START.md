# Quick Start Guide: Power BI to Email with Power Automate

Get started in 15 minutes! This guide provides a simplified workflow to get your first Power BI data email report running.

## 🚀 Quick Setup (5 Steps)

### Step 1: Get Your Power BI IDs (5 min)

1. Go to [Power BI Service](https://app.powerbi.com)
2. Open your workspace
3. **Get Workspace ID**: 
   - Look at the URL: `https://app.powerbi.com/groups/{WORKSPACE-ID}/...`
   - Copy the GUID after `/groups/`
4. **Get Dataset ID**:
   - Click on a report
   - Go to Settings → Dataset Settings
   - The URL contains: `.../datasets/{DATASET-ID}/...`
   - Copy this GUID

### Step 2: Create the Flow (3 min)

1. Go to [Power Automate](https://make.powerautomate.com)
2. Click **"+ Create"** → **"Scheduled cloud flow"**
3. Name: `Power BI Daily Report`
4. Schedule: Choose your frequency (Daily recommended)
5. Click **Create**

### Step 3: Add Power BI Action (2 min)

1. Click **"+ New step"**
2. Search: `Power BI`
3. Select: **"Run a query against a dataset"**
4. Sign in if prompted
5. Fill in:
   - **Workspace**: Paste your Workspace ID
   - **Dataset**: Paste your Dataset ID
   - **Query**: Start simple:
     ```dax
     EVALUATE TOPN(10, 'YourTableName')
     ```
     *(Replace 'YourTableName' with your actual table)*

### Step 4: Create HTML Table (2 min)

1. Click **"+ New step"**
2. Search: `Create HTML table`
3. Select: **"Create HTML table"** (Data Operations)
4. In **From** field, click in the box and select:
   - From Dynamic content: `results` (from Power BI step)
   - Or use this expression:
     ```
     body('Run_a_query_against_a_dataset')?['results']?[0]?['tables']?[0]?['rows']
     ```
5. Columns: Leave as **"Automatic"**

### Step 5: Send Email (3 min)

1. Click **"+ New step"**
2. Search: `send email`
3. Select: **"Send an email (V2)"** - Office 365 Outlook
4. Fill in:
   - **To**: Your email address
   - **Subject**: `Power BI Report - Test`
   - **Body**: Click in body, then select `output` from Create HTML table step
5. Click **Show advanced options**
6. Set **Is HTML**: `Yes`

### Step 6: Test! (30 seconds)

1. Click **Save**
2. Click **Test** → **Manually** → **Test**
3. Check your email! 📧

---

## ✨ Make It Better (Optional Enhancements)

### Add Better Email Styling

Replace the Body in Step 5 with this:

```html
<!DOCTYPE html>
<html>
<head>
<style>
  body { font-family: Arial, sans-serif; padding: 20px; }
  h2 { color: #0078D4; }
  table { border-collapse: collapse; width: 100%; margin-top: 20px; }
  th { background-color: #0078D4; color: white; padding: 12px; text-align: left; }
  td { padding: 10px; border: 1px solid #ddd; }
  tr:nth-child(even) { background-color: #f2f2f2; }
</style>
</head>
<body>
  <h2>📊 Power BI Data Report</h2>
  <p><strong>Generated:</strong> @{formatDateTime(utcNow(), 'yyyy-MM-dd HH:mm')}</p>
  
  @{body('Create_HTML_table')}
  
  <p style="color: #666; font-size: 12px; margin-top: 20px;">
    Automated report from Power Automate
  </p>
</body>
</html>
```

### Add Data Transformations

Between Power BI and Create HTML table:

1. Add **"Select"** action (Data Operations)
2. **From**: Same as Create HTML table (Power BI results)
3. **Map**: Transform your data

Example transformation:
```javascript
{
  "Product": "@item()?['ProductName[Value]']",
  "Sales": "@formatNumber(item()?['SalesAmount[Value]'], 'C2')",
  "Date": "@formatDateTime(item()?['OrderDate[Value]'], 'yyyy-MM-dd')",
  "Status": "@if(greater(item()?['SalesAmount[Value]'], 1000), 'High', 'Low')"
}
```

4. Then use **Select** output in Create HTML table instead

---

## 🔧 Common Issues & Fixes

### ❌ "The query is invalid"
**Fix**: Check your table name is correct in the DAX query
```dax
EVALUATE 'Sales'  // ✅ Correct - use quotes for table names
EVALUATE Sales    // ❌ Wrong
```

### ❌ Email shows raw code instead of table
**Fix**: Make sure **"Is HTML"** is set to **Yes** in email settings

### ❌ No data in email
**Fix**: 
1. Check Power BI query returns data (test in Power BI first)
2. Verify the expression in Create HTML table
3. Make sure you selected the correct dynamic content

### ❌ Permission errors
**Fix**: 
1. Reconnect Power BI in Power Automate
2. Ensure you have access to the workspace
3. Check dataset permissions in Power BI

---

## 📝 Example DAX Queries

### Get Last 7 Days of Data
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= TODAY() - 7
)
```

### Get Top 20 Products by Sales
```dax
EVALUATE 
TOPN(
    20,
    'Sales',
    'Sales'[Amount],
    DESC
)
```

### Get Summary by Category
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    'Product'[Category],
    "Total Sales", SUM('Sales'[Amount]),
    "Order Count", COUNT('Sales'[OrderID])
)
```

### Get Current Month Data
```dax
EVALUATE 
FILTER(
    'Sales',
    AND(
        YEAR('Sales'[Date]) = YEAR(TODAY()),
        MONTH('Sales'[Date]) = MONTH(TODAY())
    )
)
```

---

## 🎯 Next Steps

1. **Review Full Documentation**: See [SETUP-GUIDE.md](SETUP-GUIDE.md) for detailed instructions
2. **Explore Transformations**: Check [TRANSFORMATION-EXAMPLES.md](TRANSFORMATION-EXAMPLES.md) for advanced formatting
3. **Customize Schedule**: Adjust trigger to run at optimal times
4. **Add Recipients**: Add more email addresses (separate with semicolon)
5. **Add Error Handling**: Use Scope actions for production flows

---

## 📚 Resources

- **Power Automate**: https://make.powerautomate.com
- **Power BI Service**: https://app.powerbi.com
- **DAX Guide**: https://dax.guide
- **Expression Reference**: https://docs.microsoft.com/en-us/power-automate/expressions-reference

---

**Need Help?**
- Check the flow run history for detailed error messages
- Test your DAX query in Power BI Desktop first
- Start simple and add complexity gradually

**Success?** 🎉
Once working, explore the detailed guides for advanced features like:
- Conditional formatting
- Multiple recipients
- Data filtering by user
- Attaching Excel files
- Custom visualizations

---

*Created: 2025-10-17 | Version: 1.0*
