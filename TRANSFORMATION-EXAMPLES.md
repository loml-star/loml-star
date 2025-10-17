# Power Automate Data Transformation Examples

This document provides comprehensive examples for transforming Power BI data in Power Automate before sending via email.

## Table of Contents
1. [Basic Transformations](#basic-transformations)
2. [Date & Time Formatting](#date--time-formatting)
3. [Number & Currency Formatting](#number--currency-formatting)
4. [Conditional Logic](#conditional-logic)
5. [String Manipulations](#string-manipulations)
6. [Aggregations & Calculations](#aggregations--calculations)
7. [Complex Scenarios](#complex-scenarios)

---

## Basic Transformations

### Simple Field Mapping

```javascript
// In the Select action, map fields directly
{
  "ProductName": "@item()?['Product[Value]']",
  "SalesAmount": "@item()?['Sales[Value]']",
  "Date": "@item()?['Date[Value]']"
}
```

### Renaming Fields

```javascript
{
  "Product": "@item()?['ProductName[Value]']",
  "Revenue": "@item()?['TotalSales[Value]']",
  "Rep": "@item()?['SalesRepresentative[Value]']"
}
```

---

## Date & Time Formatting

### Standard Date Formats

```javascript
// ISO format: 2025-10-17
formatDateTime(item()?['Date[Value]'], 'yyyy-MM-dd')

// US format: 10/17/2025
formatDateTime(item()?['Date[Value]'], 'MM/dd/yyyy')

// UK format: 17/10/2025
formatDateTime(item()?['Date[Value]'], 'dd/MM/yyyy')

// Long format: October 17, 2025
formatDateTime(item()?['Date[Value]'], 'MMMM dd, yyyy')

// Short month: Oct 17, 2025
formatDateTime(item()?['Date[Value]'], 'MMM dd, yyyy')

// Day of week: Thursday, October 17, 2025
formatDateTime(item()?['Date[Value]'], 'dddd, MMMM dd, yyyy')
```

### Time Formatting

```javascript
// 24-hour format: 14:30:00
formatDateTime(item()?['DateTime[Value]'], 'HH:mm:ss')

// 12-hour format: 2:30 PM
formatDateTime(item()?['DateTime[Value]'], 'hh:mm tt')

// Date and time: 2025-10-17 14:30
formatDateTime(item()?['DateTime[Value]'], 'yyyy-MM-dd HH:mm')
```

### Relative Dates

```javascript
// Days since date
div(sub(ticks(utcNow()), ticks(item()?['Date[Value]'])), 864000000000)

// Is this week?
if(
  and(
    greaterOrEquals(item()?['Date[Value]'], startOfWeek(utcNow())),
    less(item()?['Date[Value]'], addDays(startOfWeek(utcNow()), 7))
  ),
  'This Week',
  'Other'
)
```

---

## Number & Currency Formatting

### Currency Formatting

```javascript
// USD: $1,234.56
formatNumber(item()?['Amount[Value]'], 'C2')

// USD with symbol: $1,234.56
concat('$', formatNumber(item()?['Amount[Value]'], 'N2'))

// EUR: €1,234.56
concat('€', formatNumber(item()?['Amount[Value]'], 'N2'))

// GBP: £1,234.56
concat('£', formatNumber(item()?['Amount[Value]'], 'N2'))

// Large numbers with K/M notation
if(
  greater(item()?['Amount[Value]'], 1000000),
  concat(formatNumber(div(item()?['Amount[Value]'], 1000000), 'N2'), 'M'),
  if(
    greater(item()?['Amount[Value]'], 1000),
    concat(formatNumber(div(item()?['Amount[Value]'], 1000), 'N2'), 'K'),
    formatNumber(item()?['Amount[Value]'], 'N2')
  )
)
```

### Number Formatting

```javascript
// Two decimal places: 1234.56
formatNumber(item()?['Value[Value]'], 'N2')

// No decimals: 1,235
formatNumber(item()?['Value[Value]'], 'N0')

// Four decimal places: 1234.5678
formatNumber(item()?['Value[Value]'], 'N4')

// Percentage: 45.67%
concat(formatNumber(mul(item()?['Rate[Value]'], 100), 'N2'), '%')

// Fixed width: 0012.34
formatNumber(item()?['Value[Value]'], '0000.00')
```

### Scientific Notation

```javascript
// Scientific: 1.23E+04
formatNumber(item()?['Value[Value]'], 'E2')
```

---

## Conditional Logic

### Simple If-Else

```javascript
// Status based on value
if(greater(item()?['Sales[Value]'], 10000), 'High', 'Low')

// Multiple conditions
if(
  greater(item()?['Sales[Value]'], 10000),
  'Excellent',
  if(
    greater(item()?['Sales[Value]'], 5000),
    'Good',
    'Needs Improvement'
  )
)
```

### Status Indicators

```javascript
// Traffic light status
if(
  greaterOrEquals(item()?['Performance[Value]'], 90),
  '🟢 Excellent',
  if(
    greaterOrEquals(item()?['Performance[Value]'], 70),
    '🟡 Good',
    '🔴 Poor'
  )
)

// Star ratings
if(
  greaterOrEquals(item()?['Rating[Value]'], 4.5),
  '⭐⭐⭐⭐⭐',
  if(
    greaterOrEquals(item()?['Rating[Value]'], 3.5),
    '⭐⭐⭐⭐',
    if(
      greaterOrEquals(item()?['Rating[Value]'], 2.5),
      '⭐⭐⭐',
      '⭐⭐'
    )
  )
)
```

### Complex Conditions

```javascript
// Multiple AND conditions
if(
  and(
    greater(item()?['Sales[Value]'], 10000),
    equals(item()?['Status[Value]'], 'Active'),
    greaterOrEquals(item()?['Rating[Value]'], 4.0)
  ),
  'Top Performer',
  'Standard'
)

// Multiple OR conditions
if(
  or(
    equals(item()?['Category[Value]'], 'VIP'),
    greater(item()?['Sales[Value]'], 50000),
    equals(item()?['IsPreferred[Value]'], true)
  ),
  'Priority',
  'Regular'
)
```

### Null Handling

```javascript
// Default value if null
if(empty(item()?['Value[Value]']), 'N/A', item()?['Value[Value]'])

// Coalesce (first non-null value)
coalesce(
  item()?['PreferredEmail[Value]'],
  item()?['SecondaryEmail[Value]'],
  'no-email@example.com'
)
```

---

## String Manipulations

### Case Conversion

```javascript
// UPPERCASE
toUpper(item()?['Text[Value]'])

// lowercase
toLower(item()?['Text[Value]'])

// Title Case (custom)
concat(
  toUpper(substring(item()?['Text[Value]'], 0, 1)),
  toLower(substring(item()?['Text[Value]'], 1))
)
```

### String Concatenation

```javascript
// Simple concatenation
concat(item()?['FirstName[Value]'], ' ', item()?['LastName[Value]'])

// With formatting
concat(
  item()?['FirstName[Value]'],
  ' ',
  item()?['LastName[Value]'],
  ' (',
  item()?['EmployeeId[Value]'],
  ')'
)

// Join multiple fields
concat(
  item()?['Street[Value]'],
  ', ',
  item()?['City[Value]'],
  ', ',
  item()?['State[Value]'],
  ' ',
  item()?['Zip[Value]']
)
```

### Substring & Trimming

```javascript
// First 10 characters
substring(item()?['Description[Value]'], 0, 10)

// Last 5 characters
substring(
  item()?['Text[Value]'],
  sub(length(item()?['Text[Value]']), 5),
  5
)

// Trim whitespace
trim(item()?['Text[Value]'])

// Truncate with ellipsis
if(
  greater(length(item()?['Description[Value]']), 50),
  concat(substring(item()?['Description[Value]'], 0, 47), '...'),
  item()?['Description[Value]']
)
```

### String Replacement

```javascript
// Replace text
replace(item()?['Text[Value]'], 'old', 'new')

// Remove characters
replace(item()?['Phone[Value]'], '-', '')

// Multiple replacements (chain)
replace(
  replace(
    replace(item()?['Text[Value]'], '-', ''),
    ' ',
    ''
  ),
  '(',
  ''
)
```

### String Checks

```javascript
// Contains
if(contains(item()?['Text[Value]'], 'keyword'), 'Yes', 'No')

// Starts with
if(startsWith(item()?['Code[Value]'], 'A'), 'Type A', 'Other')

// Ends with
if(endsWith(item()?['Email[Value]'], '@company.com'), 'Internal', 'External')

// Is empty
if(empty(item()?['Value[Value]']), 'Empty', 'Has Value')
```

---

## Aggregations & Calculations

### Mathematical Operations

```javascript
// Addition
add(item()?['Value1[Value]'], item()?['Value2[Value]'])

// Subtraction
sub(item()?['Value1[Value]'], item()?['Value2[Value]'])

// Multiplication
mul(item()?['Quantity[Value]'], item()?['Price[Value]'])

// Division (with null check)
if(
  equals(item()?['Denominator[Value]'], 0),
  0,
  div(item()?['Numerator[Value]'], item()?['Denominator[Value]'])
)

// Percentage change
mul(
  div(
    sub(item()?['Current[Value]'], item()?['Previous[Value]']),
    item()?['Previous[Value]']
  ),
  100
)
```

### Statistical Calculations

```javascript
// Average (in Select - requires array of values)
div(
  add(
    add(item()?['Q1[Value]'], item()?['Q2[Value]']),
    add(item()?['Q3[Value]'], item()?['Q4[Value]'])
  ),
  4
)

// Variance from target
sub(item()?['Actual[Value]'], item()?['Target[Value]'])

// Variance percentage
concat(
  formatNumber(
    mul(
      div(
        sub(item()?['Actual[Value]'], item()?['Target[Value]']),
        item()?['Target[Value]']
      ),
      100
    ),
    'N2'
  ),
  '%'
)
```

### Running Totals (Using Compose/Variables)

```javascript
// Initialize variable before Select action
// Name: RunningTotal, Type: Integer, Value: 0

// In Apply to each (if needed):
// Set variable: add(variables('RunningTotal'), item()?['Amount[Value]'])
```

---

## Complex Scenarios

### Scenario 1: Sales Performance Report

```javascript
{
  "Sales Representative": "@item()?['SalesRep[Value]']",
  "Total Sales": "@formatNumber(item()?['TotalSales[Value]'], 'C2')",
  "Target": "@formatNumber(item()?['Target[Value]'], 'C2')",
  "Achievement": "@concat(formatNumber(mul(div(item()?['TotalSales[Value]'], item()?['Target[Value]']), 100), 'N1'), '%')",
  "Status": "@if(greaterOrEquals(div(item()?['TotalSales[Value]'], item()?['Target[Value]']), 1.0), '✅ On Target', '⚠️ Below Target')",
  "Rank": "@if(greater(item()?['TotalSales[Value]'], 50000), '🥇 Top', if(greater(item()?['TotalSales[Value]'], 30000), '🥈 Mid', '🥉 Entry'))"
}
```

### Scenario 2: Inventory Alert Report

```javascript
{
  "Product": "@item()?['ProductName[Value]']",
  "Current Stock": "@formatNumber(item()?['StockLevel[Value]'], 'N0')",
  "Minimum Required": "@formatNumber(item()?['MinStock[Value]'], 'N0')",
  "Status": "@if(less(item()?['StockLevel[Value]'], item()?['MinStock[Value]']), '🔴 Critical', if(less(item()?['StockLevel[Value]'], mul(item()?['MinStock[Value]'], 1.5)), '🟡 Low', '🟢 OK'))",
  "Reorder Needed": "@if(less(item()?['StockLevel[Value]'], item()?['MinStock[Value]']), formatNumber(sub(item()?['MinStock[Value]'], item()?['StockLevel[Value]']), 'N0'), 'No')",
  "Days Until Stockout": "@if(greater(item()?['DailyUsage[Value]'], 0), formatNumber(div(item()?['StockLevel[Value]'], item()?['DailyUsage[Value]']), 'N0'), 'N/A')"
}
```

### Scenario 3: Customer Segmentation

```javascript
{
  "Customer": "@item()?['CustomerName[Value]']",
  "Total Purchases": "@formatNumber(item()?['TotalPurchases[Value]'], 'C2')",
  "Last Purchase": "@formatDateTime(item()?['LastPurchaseDate[Value]'], 'MMM dd, yyyy')",
  "Days Since Last Purchase": "@div(sub(ticks(utcNow()), ticks(item()?['LastPurchaseDate[Value]'])), 864000000000)",
  "Segment": "@if(and(greater(item()?['TotalPurchases[Value]'], 10000), less(div(sub(ticks(utcNow()), ticks(item()?['LastPurchaseDate[Value]'])), 864000000000), 90)), '💎 VIP Active', if(greater(item()?['TotalPurchases[Value]'], 10000), '⭐ VIP Inactive', if(less(div(sub(ticks(utcNow()), ticks(item()?['LastPurchaseDate[Value]'])), 864000000000), 90), '✅ Regular Active', '⚠️ At Risk')))",
  "Action Required": "@if(greater(div(sub(ticks(utcNow()), ticks(item()?['LastPurchaseDate[Value]'])), 864000000000), 180), 'Re-engagement Campaign', 'Monitor')"
}
```

### Scenario 4: Financial Summary

```javascript
{
  "Department": "@item()?['Department[Value]']",
  "Budget": "@formatNumber(item()?['Budget[Value]'], 'C0')",
  "Spent": "@formatNumber(item()?['Spent[Value]'], 'C0')",
  "Remaining": "@formatNumber(sub(item()?['Budget[Value]'], item()?['Spent[Value]']), 'C0')",
  "Utilization": "@concat(formatNumber(mul(div(item()?['Spent[Value]'], item()?['Budget[Value]']), 100), 'N1'), '%')",
  "Budget Status": "@if(greater(div(item()?['Spent[Value]'], item()?['Budget[Value]']), 1.0), '🔴 Over Budget', if(greater(div(item()?['Spent[Value]'], item()?['Budget[Value]']), 0.9), '🟡 Near Limit', '🟢 Within Budget'))",
  "Projected EOY": "@formatNumber(mul(item()?['Spent[Value]'], div(365, dayOfYear(utcNow()))), 'C0')"
}
```

### Scenario 5: Project Timeline

```javascript
{
  "Project": "@item()?['ProjectName[Value]']",
  "Start Date": "@formatDateTime(item()?['StartDate[Value]'], 'MMM dd')",
  "Due Date": "@formatDateTime(item()?['DueDate[Value]'], 'MMM dd')",
  "Days Remaining": "@div(sub(ticks(item()?['DueDate[Value]']), ticks(utcNow())), 864000000000)",
  "Completion": "@concat(formatNumber(mul(item()?['Completion[Value]'], 100), 'N0'), '%')",
  "Progress Bar": "@concat(repeat('█', int(mul(item()?['Completion[Value]'], 10))), repeat('░', sub(10, int(mul(item()?['Completion[Value]'], 10))))))",
  "Status": "@if(and(less(div(sub(ticks(item()?['DueDate[Value]']), ticks(utcNow())), 864000000000), 7), less(item()?['Completion[Value]'], 0.8)), '🔴 At Risk', if(greaterOrEquals(item()?['Completion[Value]'], 0.9), '🟢 On Track', '🟡 Monitor'))",
  "Owner": "@item()?['ProjectOwner[Value]']"
}
```

---

## Advanced Expression Reference

### Repeat Function (for visual elements)

```javascript
// Progress bar (10 blocks)
concat(
  repeat('█', int(mul(item()?['Progress[Value]'], 10))),
  repeat('░', sub(10, int(mul(item()?['Progress[Value]'], 10))))
)

// Star rating
repeat('⭐', int(item()?['Rating[Value]']))
```

### Array Operations (with Compose actions)

```javascript
// Join array elements
join(variables('ArrayVariable'), ', ')

// Filter array
filter(variables('ArrayVariable'), greater(item(), 100))

// Map array
select(variables('ArrayVariable'), mul(item(), 2))
```

### JSON Parsing

```javascript
// Parse JSON string
json(item()?['JsonField[Value]'])

// Access nested property
json(item()?['JsonField[Value]'])?['property']?['nestedProperty']
```

---

## Tips & Best Practices

1. **Always use null-safe navigation**: Use `?` when accessing properties
   ```javascript
   item()?['Field[Value]']  // Good
   item()['Field[Value]']   // May fail if item is null
   ```

2. **Test expressions in Compose actions first** before using in Select

3. **Use variables for complex calculations** that are reused multiple times

4. **Handle division by zero**:
   ```javascript
   if(equals(item()?['Denominator[Value]'], 0), 0, div(item()?['Numerator[Value]'], item()?['Denominator[Value]']))
   ```

5. **Format dates consistently** across your reports

6. **Use meaningful field names** in your transformations for better readability

7. **Add comments** using the description field in actions

8. **Test with edge cases**: null values, very large numbers, very long strings

---

**Created**: 2025-10-17  
**Version**: 1.0
