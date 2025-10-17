# Power Automate Flow Workflow Diagram

This document provides a visual representation of the Power BI to Email automation flow.

## 🔄 Complete Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        POWER AUTOMATE FLOW                       │
│              Power BI Data to Email Table Report                │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ TRIGGER                                                          │
├─────────────────────────────────────────────────────────────────┤
│  ⏰ Recurrence                                                   │
│  • Frequency: Daily, Weekly, Monthly, or Custom                 │
│  • Time: Set specific time (e.g., 8:00 AM)                      │
│  • Timezone: Configure for your region                          │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: GET POWER BI DATA                                       │
├─────────────────────────────────────────────────────────────────┤
│  📊 Run a Query Against a Dataset (Power BI)                    │
│  • Workspace ID: {YOUR-WORKSPACE-ID}                            │
│  • Dataset ID: {YOUR-DATASET-ID}                                │
│  • Query (DAX):                                                 │
│    EVALUATE TOPN(100, 'SalesTable')                             │
│                                                                  │
│  Output: JSON array of data rows                                │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: PARSE JSON RESPONSE                                     │
├─────────────────────────────────────────────────────────────────┤
│  🔍 Parse JSON (Data Operations)                                │
│  • Content: body('Power_BI')?['results'][0]['tables'][0]['rows']│
│  • Schema: Define column structure                              │
│                                                                  │
│  Output: Structured data array                                  │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: TRANSFORM DATA (Optional but Recommended)               │
├─────────────────────────────────────────────────────────────────┤
│  🔄 Select (Data Operations)                                    │
│  • Map fields                                                   │
│  • Format currency: formatNumber(item()?['Sales'], 'C2')        │
│  • Format dates: formatDateTime(item()?['Date'], 'yyyy-MM-dd')  │
│  • Add logic: if(greater(item()?['Amount'], 1000), 'High', 'Low')│
│  • Calculate: mul(item()?['Qty'], item()?['Price'])             │
│                                                                  │
│  Output: Transformed data array                                 │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: CREATE HTML TABLE                                       │
├─────────────────────────────────────────────────────────────────┤
│  📋 Create HTML Table (Data Operations)                         │
│  • From: Output from Select (or Parse JSON)                     │
│  • Columns: Automatic or Custom                                 │
│  • Include headers: Yes                                         │
│                                                                  │
│  Output: HTML table string                                      │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: COMPOSE EMAIL BODY (Optional for Styling)              │
├─────────────────────────────────────────────────────────────────┤
│  ✍️ Compose (Data Operations)                                   │
│  • Wrap HTML table with styling                                 │
│  • Add header, footer, summary                                  │
│  • Apply CSS for professional look                              │
│  • Add dynamic content (date, record count, etc.)               │
│                                                                  │
│  Output: Styled HTML email body                                 │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 6: SEND EMAIL                                              │
├─────────────────────────────────────────────────────────────────┤
│  📧 Send an Email (V2) - Office 365 Outlook                     │
│  • To: recipient@example.com                                    │
│  • Subject: Power BI Report - {Date}                            │
│  • Body: Output from Compose (or HTML table)                    │
│  • Importance: Normal                                           │
│  • Is HTML: Yes                                                 │
│                                                                  │
│  Output: Email sent ✅                                          │
└─────────────────────────────────────────────────────────────────┘
```

## 📊 Data Flow

```
Power BI Dataset
       │
       │ DAX Query
       ▼
  Raw JSON Data
  {
    "results": [{
      "tables": [{
        "rows": [
          {"Column1[Value]": "A", "Column2[Value]": 100},
          {"Column1[Value]": "B", "Column2[Value]": 200}
        ]
      }]
    }]
  }
       │
       │ Parse JSON
       ▼
  Structured Array
  [
    {"Column1[Value]": "A", "Column2[Value]": 100},
    {"Column1[Value]": "B", "Column2[Value]": 200}
  ]
       │
       │ Transform (Select)
       ▼
  Formatted Data
  [
    {"Product": "A", "Sales": "$100.00", "Status": "Low"},
    {"Product": "B", "Sales": "$200.00", "Status": "Low"}
  ]
       │
       │ Create HTML Table
       ▼
  HTML Table
  <table>
    <tr><th>Product</th><th>Sales</th><th>Status</th></tr>
    <tr><td>A</td><td>$100.00</td><td>Low</td></tr>
    <tr><td>B</td><td>$200.00</td><td>Low</td></tr>
  </table>
       │
       │ Compose (Style)
       ▼
  Styled Email HTML
  <html>
    <head><style>...</style></head>
    <body>
      <h2>Report</h2>
      <table>...</table>
    </body>
  </html>
       │
       │ Send Email
       ▼
  📧 Email Delivered
```

## 🔀 Decision Flow

```
                    ┌─────────────┐
                    │   Trigger   │
                    │  Activates  │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │ Query Power │
                    │     BI      │
                    └──────┬──────┘
                           │
                ┌──────────┴──────────┐
                │                     │
                ▼                     ▼
         ┌──────────┐          ┌──────────┐
         │ Success? │          │  Error?  │
         └────┬─────┘          └────┬─────┘
              │                     │
        Yes   │                     │ Handle Error
              ▼                     │ Send Alert
       ┌─────────────┐              │
       │ Parse Data  │              │
       └──────┬──────┘              │
              │                     │
       ┌──────┴──────┐              │
       │             │              │
       ▼             ▼              │
┌──────────┐  ┌──────────┐          │
│Data Rows │  │No Data?  │          │
│ Found?   │  │Skip Email│          │
└────┬─────┘  └──────────┘          │
     │                              │
     ▼                              │
┌─────────────┐                     │
│ Transform   │                     │
│    Data     │                     │
└──────┬──────┘                     │
       │                            │
       ▼                            │
┌─────────────┐                     │
│Create Table │                     │
└──────┬──────┘                     │
       │                            │
       ▼                            │
┌─────────────┐                     │
│ Send Email  │◄────────────────────┘
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Complete   │
│     ✅      │
└─────────────┘
```

## ⚙️ Error Handling Flow

```
                    ┌─────────────────┐
                    │   Any Action    │
                    └────────┬────────┘
                             │
                  ┌──────────┴──────────┐
                  │                     │
                  ▼                     ▼
           ┌──────────┐          ┌──────────┐
           │ Success  │          │  Failed  │
           └────┬─────┘          └────┬─────┘
                │                     │
                ▼                     ▼
         ┌─────────────┐       ┌─────────────┐
         │  Continue   │       │    Scope    │
         │  to Next    │       │   (Error    │
         │   Action    │       │  Handling)  │
         └─────────────┘       └──────┬──────┘
                                      │
                         ┌────────────┴────────────┐
                         │                         │
                         ▼                         ▼
                  ┌─────────────┐          ┌─────────────┐
                  │ Send Error  │          │  Log to     │
                  │   Email     │          │ SharePoint  │
                  └─────────────┘          └─────────────┘
```

## 🎯 Transformation Examples Flow

```
Input Data: {"Sales[Value]": 1234.56, "Date[Value]": "2025-10-17"}
     │
     ▼
┌──────────────────────────────────────────────────┐
│         TRANSFORMATION LAYER (Select)            │
├──────────────────────────────────────────────────┤
│                                                  │
│  Field 1: Sales                                  │
│  ┌────────────────────────────────────────────┐  │
│  │ formatNumber(item()?['Sales[Value]'], 'C2')│  │
│  └──────────────────┬─────────────────────────┘  │
│                     │                            │
│                     ▼                            │
│              Output: "$1,234.56"                 │
│                                                  │
│  Field 2: Date                                   │
│  ┌────────────────────────────────────────────┐  │
│  │ formatDateTime(item()?['Date[Value]'],     │  │
│  │                'MMM dd, yyyy')             │  │
│  └──────────────────┬─────────────────────────┘  │
│                     │                            │
│                     ▼                            │
│              Output: "Oct 17, 2025"              │
│                                                  │
│  Field 3: Status (Calculated)                    │
│  ┌────────────────────────────────────────────┐  │
│  │ if(greater(item()?['Sales[Value]'], 1000), │  │
│  │    '🟢 High', '🟡 Low')                     │  │
│  └──────────────────┬─────────────────────────┘  │
│                     │                            │
│                     ▼                            │
│              Output: "🟢 High"                    │
│                                                  │
└──────────────────────────────────────────────────┘
     │
     ▼
Transformed Data: {
  "Sales": "$1,234.56",
  "Date": "Oct 17, 2025",
  "Status": "🟢 High"
}
```

## 🔄 Conditional Logic Flow

```
                    Sales Amount
                         │
                         ▼
                  ┌─────────────┐
                  │  > $10,000? │
                  └──────┬──────┘
                         │
              ┌──────────┴──────────┐
              │                     │
            Yes │                   │ No
              │                     │
              ▼                     ▼
       ┌──────────────┐      ┌─────────────┐
       │"🥇 Excellent"│      │  > $5,000?  │
       └──────────────┘      └──────┬──────┘
                                    │
                         ┌──────────┴──────────┐
                         │                     │
                       Yes │                   │ No
                         │                     │
                         ▼                     ▼
                  ┌──────────┐         ┌──────────────┐
                  │ "🥈 Good"│         │ "🥉 Fair"    │
                  └──────────┘         └──────────────┘
                         │                     │
                         └──────────┬──────────┘
                                    │
                                    ▼
                            Status Assigned
```

## 📅 Scheduling Options

```
┌────────────────────────────────────────────┐
│           TRIGGER OPTIONS                  │
├────────────────────────────────────────────┤
│                                            │
│  1. ⏰ Recurrence                          │
│     ├─ Hourly (Every N hours)              │
│     ├─ Daily (Specific time)               │
│     ├─ Weekly (Specific day & time)        │
│     └─ Monthly (Specific date & time)      │
│                                            │
│  2. 👤 Manual                              │
│     └─ On-demand execution                 │
│                                            │
│  3. 📩 Email Arrival                       │
│     └─ When email received with trigger    │
│                                            │
│  4. 📊 Power BI Data Refresh               │
│     └─ When dataset is refreshed           │
│                                            │
└────────────────────────────────────────────┘
```

## 🎨 Email Output Structure

```
┌────────────────────────────────────────────────────────┐
│                    EMAIL OUTPUT                        │
├────────────────────────────────────────────────────────┤
│                                                        │
│  📊 Power BI Data Report                               │
│  ════════════════════════════════════════              │
│                                                        │
│  ┌──────────────────────────────────────────┐         │
│  │  SUMMARY BOX (Optional)                  │         │
│  │  Report Date: October 17, 2025           │         │
│  │  Total Records: 25                       │         │
│  │  Generated: 08:00 AM UTC                 │         │
│  └──────────────────────────────────────────┘         │
│                                                        │
│  ┌────────────────────────────────────────────────┐   │
│  │           DATA TABLE                           │   │
│  ├─────────┬──────────┬─────────┬──────────────┤   │
│  │ Product │  Sales   │ Status  │    Date      │   │
│  ├─────────┼──────────┼─────────┼──────────────┤   │
│  │ Laptop  │$1,245.00 │ 🟢 High │ Oct 17, 2025 │   │
│  │ Mouse   │  $45.00  │ 🟡 Low  │ Oct 17, 2025 │   │
│  │ Keyboard│  $85.00  │ 🟡 Low  │ Oct 16, 2025 │   │
│  └─────────┴──────────┴─────────┴──────────────┘   │
│                                                        │
│  ────────────────────────────────────────────         │
│  This report was automatically generated              │
│  by Power Automate on 2025-10-17 08:00 UTC            │
│                                                        │
└────────────────────────────────────────────────────────┘
```

## 🔍 Detailed Step Breakdown

### Step 1: Power BI Query Execution

```
Input Parameters:
├─ Workspace ID: "abc-123-def-456"
├─ Dataset ID: "xyz-789-uvw-012"
└─ DAX Query: "EVALUATE TOPN(100, 'Sales')"

Processing:
├─ 1. Authenticate to Power BI
├─ 2. Locate workspace
├─ 3. Access dataset
├─ 4. Execute DAX query
└─ 5. Return results as JSON

Output Structure:
{
  "results": [{
    "tables": [{
      "rows": [ {...}, {...}, ... ]
    }]
  }]
}
```

### Step 2: Data Parsing

```
Input: Raw JSON from Power BI
│
├─ Extract path: results[0].tables[0].rows
│
└─ Parse schema:
    ├─ Column1[Value] → String
    ├─ Column2[Value] → Number
    └─ Column3[Value] → DateTime

Output: Structured array for processing
```

### Step 3: Transformation

```
For each row in data:
├─ Map field names
├─ Apply formatting
│  ├─ Currency: $1,234.56
│  ├─ Dates: Oct 17, 2025
│  └─ Numbers: 1,234.56
├─ Add calculated fields
│  ├─ Percentages
│  ├─ Variance
│  └─ Ranks
└─ Apply conditional logic
   ├─ Status indicators
   ├─ Color coding
   └─ Icons/emojis

Output: Transformed data array
```

## 📊 Performance Optimization

```
Query Optimization:
┌─────────────────────────┐
│  Power BI Dataset       │
│  (1M rows)              │
└───────────┬─────────────┘
            │
            │ TOPN(100, ...)  ← Limit rows
            │ FILTER(...)     ← Filter early
            │ SUMMARIZE(...)  ← Aggregate
            │
            ▼
┌─────────────────────────┐
│  Reduced Result Set     │
│  (100 rows)             │
└───────────┬─────────────┘
            │
            │ Fast processing
            │ Smaller email
            │ Better performance
            ▼
┌─────────────────────────┐
│  Email Delivered        │
│  (< 1 MB size)          │
└─────────────────────────┘
```

## 🛡️ Error Scenarios

```
Potential Errors:
├─ Power BI
│  ├─ Invalid credentials
│  ├─ Dataset not found
│  ├─ Query timeout
│  └─ Invalid DAX syntax
│
├─ Data Processing
│  ├─ Parse JSON failure
│  ├─ Schema mismatch
│  ├─ Null values
│  └─ Type conversion errors
│
└─ Email Sending
   ├─ Invalid recipient
   ├─ Email size too large
   ├─ Attachment limits
   └─ Network timeout

Mitigation:
├─ Add error handling scopes
├─ Send failure notifications
├─ Log errors to SharePoint
└─ Retry logic for transient errors
```

---

## 🎯 Key Takeaways

1. **Sequential Processing**: Each step depends on the previous one
2. **Data Transformation**: Happens between retrieval and display
3. **Error Handling**: Critical for production reliability
4. **Optimization**: Query at source, not in transformation
5. **Styling**: Applied at the end for clean separation

---

**Ready to Build?** → [QUICK-START.md](QUICK-START.md)

**Need More Details?** → [SETUP-GUIDE.md](SETUP-GUIDE.md)

---

*This workflow diagram helps visualize the complete automation process from Power BI to email delivery.*
