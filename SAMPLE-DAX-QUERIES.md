# Sample DAX Queries for Power Automate

This document contains ready-to-use DAX queries for various reporting scenarios in Power Automate.

## 📋 Table of Contents

1. [Basic Queries](#basic-queries)
2. [Time-Based Queries](#time-based-queries)
3. [Aggregation Queries](#aggregation-queries)
4. [Filtered Queries](#filtered-queries)
5. [Advanced Scenarios](#advanced-scenarios)

---

## Basic Queries

### Get All Data from a Table
```dax
EVALUATE 'Sales'
```

### Get Top N Rows
```dax
EVALUATE TOPN(100, 'Sales')
```

### Get Specific Columns
```dax
EVALUATE 
SELECTCOLUMNS(
    'Sales',
    "Product", 'Sales'[ProductName],
    "Amount", 'Sales'[SalesAmount],
    "Date", 'Sales'[OrderDate]
)
```

### Get Distinct Values
```dax
EVALUATE 
DISTINCT('Sales'[Category])
```

---

## Time-Based Queries

### Today's Data
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] = TODAY()
)
```

### Yesterday's Data
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] = TODAY() - 1
)
```

### Last 7 Days
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= TODAY() - 7 &&
    'Sales'[Date] <= TODAY()
)
```

### Last 30 Days
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= TODAY() - 30
)
```

### Current Month
```dax
EVALUATE 
FILTER(
    'Sales',
    YEAR('Sales'[Date]) = YEAR(TODAY()) &&
    MONTH('Sales'[Date]) = MONTH(TODAY())
)
```

### Previous Month
```dax
EVALUATE 
FILTER(
    'Sales',
    YEAR('Sales'[Date]) = YEAR(TODAY()) &&
    MONTH('Sales'[Date]) = MONTH(TODAY()) - 1
)
```

### Current Quarter
```dax
EVALUATE 
FILTER(
    'Sales',
    YEAR('Sales'[Date]) = YEAR(TODAY()) &&
    QUARTER('Sales'[Date]) = QUARTER(TODAY())
)
```

### Current Year
```dax
EVALUATE 
FILTER(
    'Sales',
    YEAR('Sales'[Date]) = YEAR(TODAY())
)
```

### Year-to-Date
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= DATE(YEAR(TODAY()), 1, 1) &&
    'Sales'[Date] <= TODAY()
)
```

### Last Week (Monday to Sunday)
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= TODAY() - WEEKDAY(TODAY(), 2) - 7 &&
    'Sales'[Date] < TODAY() - WEEKDAY(TODAY(), 2)
)
```

### Specific Date Range
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= DATE(2025, 1, 1) &&
    'Sales'[Date] <= DATE(2025, 12, 31)
)
```

---

## Aggregation Queries

### Sum by Category
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    'Product'[Category],
    "Total Sales", SUM('Sales'[SalesAmount]),
    "Order Count", COUNTROWS('Sales')
)
```

### Average by Product
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    'Product'[ProductName],
    "Average Sale", AVERAGE('Sales'[SalesAmount]),
    "Total Sales", SUM('Sales'[SalesAmount])
)
```

### Count by Status
```dax
EVALUATE 
SUMMARIZE(
    'Orders',
    'Orders'[Status],
    "Count", COUNTROWS('Orders')
)
```

### Min and Max
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    'Product'[ProductName],
    "Min Price", MIN('Sales'[Price]),
    "Max Price", MAX('Sales'[Price]),
    "Avg Price", AVERAGE('Sales'[Price])
)
```

### Group by Multiple Columns
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    'Product'[Category],
    'Sales'[Region],
    "Total Sales", SUM('Sales'[SalesAmount]),
    "Units Sold", SUM('Sales'[Quantity])
)
```

### Sales by Month
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        'Sales',
        'Calendar'[Year],
        'Calendar'[Month]
    ),
    "Total Sales", CALCULATE(SUM('Sales'[SalesAmount])),
    "Order Count", CALCULATE(COUNTROWS('Sales'))
)
ORDER BY 'Calendar'[Year], 'Calendar'[Month]
```

---

## Filtered Queries

### Filter by Single Value
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Category] = "Electronics"
)
```

### Filter by Multiple Values (OR)
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Category] IN {"Electronics", "Computers", "Phones"}
)
```

### Filter by Number Range
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[SalesAmount] >= 100 &&
    'Sales'[SalesAmount] <= 1000
)
```

### Filter by Text Contains
```dax
EVALUATE 
FILTER(
    'Product',
    SEARCH("laptop", 'Product'[ProductName], 1, 0) > 0
)
```

### Filter by Multiple Conditions (AND)
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Category] = "Electronics" &&
    'Sales'[SalesAmount] > 500 &&
    'Sales'[Date] >= TODAY() - 30
)
```

### Filter by Multiple Conditions (OR)
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Priority] = "High" ||
    'Sales'[SalesAmount] > 10000
)
```

### Exclude Nulls
```dax
EVALUATE 
FILTER(
    'Sales',
    NOT(ISBLANK('Sales'[CustomerEmail]))
)
```

### Top N by Value
```dax
EVALUATE 
TOPN(
    10,
    'Sales',
    'Sales'[SalesAmount],
    DESC
)
```

### Bottom N by Value
```dax
EVALUATE 
TOPN(
    10,
    'Sales',
    'Sales'[SalesAmount],
    ASC
)
```

---

## Advanced Scenarios

### Sales Performance Report
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        FILTER(
            'Sales',
            'Sales'[Date] >= TODAY() - 30
        ),
        'SalesRep'[Name]
    ),
    "Total Sales", CALCULATE(SUM('Sales'[SalesAmount])),
    "Order Count", CALCULATE(COUNTROWS('Sales')),
    "Avg Order Value", CALCULATE(AVERAGE('Sales'[SalesAmount])),
    "Target", CALCULATE(SUM('Targets'[Amount])),
    "Achievement %", 
        DIVIDE(
            CALCULATE(SUM('Sales'[SalesAmount])),
            CALCULATE(SUM('Targets'[Amount])),
            0
        ) * 100
)
ORDER BY [Total Sales] DESC
```

### Customer Analysis
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        'Sales',
        'Customer'[CustomerName],
        'Customer'[Email]
    ),
    "Total Purchases", CALCULATE(SUM('Sales'[SalesAmount])),
    "Number of Orders", CALCULATE(COUNTROWS('Sales')),
    "First Order", CALCULATE(MIN('Sales'[Date])),
    "Last Order", CALCULATE(MAX('Sales'[Date])),
    "Avg Order Value", CALCULATE(AVERAGE('Sales'[SalesAmount])),
    "Days Since Last Order", DATEDIFF(CALCULATE(MAX('Sales'[Date])), TODAY(), DAY)
)
ORDER BY [Total Purchases] DESC
```

### Inventory Status Report
```dax
EVALUATE 
ADDCOLUMNS(
    'Product',
    "Current Stock", 'Product'[StockLevel],
    "Min Stock", 'Product'[MinimumStock],
    "Status", 
        IF(
            'Product'[StockLevel] < 'Product'[MinimumStock],
            "Critical",
            IF(
                'Product'[StockLevel] < 'Product'[MinimumStock] * 1.5,
                "Low",
                "OK"
            )
        ),
    "Reorder Qty", 
        IF(
            'Product'[StockLevel] < 'Product'[MinimumStock],
            'Product'[ReorderQuantity],
            0
        ),
    "Value at Risk",
        IF(
            'Product'[StockLevel] < 'Product'[MinimumStock],
            'Product'[UnitPrice] * 'Product'[ReorderQuantity],
            0
        )
)
ORDER BY 'Product'[StockLevel] ASC
```

### Month-over-Month Comparison
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        FILTER(
            'Sales',
            'Sales'[Date] >= DATE(YEAR(TODAY()), MONTH(TODAY()) - 1, 1)
        ),
        'Product'[Category]
    ),
    "Current Month", 
        CALCULATE(
            SUM('Sales'[SalesAmount]),
            FILTER(
                'Sales',
                MONTH('Sales'[Date]) = MONTH(TODAY())
            )
        ),
    "Previous Month", 
        CALCULATE(
            SUM('Sales'[SalesAmount]),
            FILTER(
                'Sales',
                MONTH('Sales'[Date]) = MONTH(TODAY()) - 1
            )
        ),
    "Change", 
        CALCULATE(SUM('Sales'[SalesAmount]), 
            FILTER('Sales', MONTH('Sales'[Date]) = MONTH(TODAY()))
        ) - 
        CALCULATE(SUM('Sales'[SalesAmount]), 
            FILTER('Sales', MONTH('Sales'[Date]) = MONTH(TODAY()) - 1)
        ),
    "Change %",
        DIVIDE(
            CALCULATE(SUM('Sales'[SalesAmount]), 
                FILTER('Sales', MONTH('Sales'[Date]) = MONTH(TODAY()))
            ) - 
            CALCULATE(SUM('Sales'[SalesAmount]), 
                FILTER('Sales', MONTH('Sales'[Date]) = MONTH(TODAY()) - 1)
            ),
            CALCULATE(SUM('Sales'[SalesAmount]), 
                FILTER('Sales', MONTH('Sales'[Date]) = MONTH(TODAY()) - 1)
            ),
            0
        ) * 100
)
```

### Exception Report (High-Value or Overdue)
```dax
EVALUATE 
ADDCOLUMNS(
    FILTER(
        'Orders',
        'Orders'[Amount] > 5000 ||
        'Orders'[DueDate] < TODAY() && 'Orders'[Status] <> "Completed"
    ),
    "Exception Type",
        IF(
            'Orders'[Amount] > 5000,
            "High Value",
            "Overdue"
        ),
    "Days Overdue",
        IF(
            'Orders'[DueDate] < TODAY(),
            DATEDIFF('Orders'[DueDate], TODAY(), DAY),
            0
        ),
    "Priority",
        IF(
            'Orders'[Amount] > 10000 || DATEDIFF('Orders'[DueDate], TODAY(), DAY) > 7,
            "Critical",
            "High"
        )
)
ORDER BY 'Orders'[Amount] DESC
```

### Product Performance (ABC Analysis)
```dax
EVALUATE 
ADDCOLUMNS(
    TOPN(
        100,
        ADDCOLUMNS(
            SUMMARIZE(
                'Sales',
                'Product'[ProductName]
            ),
            "Total Revenue", CALCULATE(SUM('Sales'[SalesAmount])),
            "Units Sold", CALCULATE(SUM('Sales'[Quantity])),
            "Orders", CALCULATE(COUNTROWS('Sales'))
        ),
        [Total Revenue],
        DESC
    ),
    "Avg Price", DIVIDE([Total Revenue], [Units Sold], 0),
    "Revenue Rank", RANKX(ALL('Product'), [Total Revenue], , DESC),
    "Classification",
        VAR TotalRev = CALCULATE(SUM('Sales'[SalesAmount]), ALL('Product'))
        VAR ProductRev = [Total Revenue]
        VAR RevShare = DIVIDE(ProductRev, TotalRev, 0)
        RETURN
            IF(RevShare > 0.2, "A", IF(RevShare > 0.05, "B", "C"))
)
```

### Regional Sales Breakdown
```dax
EVALUATE 
ADDCOLUMNS(
    CROSSJOIN(
        DISTINCT('Sales'[Region]),
        DISTINCT('Product'[Category])
    ),
    "Sales", 
        CALCULATE(
            SUM('Sales'[SalesAmount])
        ),
    "% of Total",
        DIVIDE(
            CALCULATE(SUM('Sales'[SalesAmount])),
            CALCULATE(SUM('Sales'[SalesAmount]), ALL('Sales')),
            0
        ) * 100,
    "% of Region",
        DIVIDE(
            CALCULATE(SUM('Sales'[SalesAmount])),
            CALCULATE(SUM('Sales'[SalesAmount]), ALLEXCEPT('Sales', 'Sales'[Region])),
            0
        ) * 100
)
ORDER BY 'Sales'[Region], [Sales] DESC
```

### Cohort Analysis (Customer Retention)
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        'Customer',
        'Customer'[CustomerName]
    ),
    "First Purchase Month", 
        FORMAT(CALCULATE(MIN('Sales'[Date])), "YYYY-MM"),
    "Total Purchases", 
        CALCULATE(SUM('Sales'[SalesAmount])),
    "Number of Orders", 
        CALCULATE(COUNTROWS('Sales')),
    "Months Active", 
        DATEDIFF(
            CALCULATE(MIN('Sales'[Date])),
            CALCULATE(MAX('Sales'[Date])),
            MONTH
        ) + 1,
    "Avg Monthly Value",
        DIVIDE(
            CALCULATE(SUM('Sales'[SalesAmount])),
            DATEDIFF(
                CALCULATE(MIN('Sales'[Date])),
                CALCULATE(MAX('Sales'[Date])),
                MONTH
            ) + 1,
            0
        ),
    "Status",
        IF(
            CALCULATE(MAX('Sales'[Date])) >= TODAY() - 90,
            "Active",
            IF(
                CALCULATE(MAX('Sales'[Date])) >= TODAY() - 180,
                "At Risk",
                "Inactive"
            )
        )
)
```

---

## Tips for Writing DAX Queries

### 1. Always Test in Power BI Desktop First
Before using in Power Automate, test your DAX in Power BI Desktop using DAX Studio or the Performance Analyzer.

### 2. Use Proper Table and Column References
```dax
// Correct
'Table Name'[Column Name]

// Wrong
[TableName].[ColumnName]
```

### 3. Format for Readability
```dax
EVALUATE 
ADDCOLUMNS(
    FILTER(
        'Sales',
        'Sales'[Date] >= TODAY() - 30
    ),
    "Total", SUM('Sales'[Amount]),
    "Count", COUNTROWS('Sales')
)
```

### 4. Use Variables for Complex Calculations
```dax
EVALUATE 
ADDCOLUMNS(
    'Sales',
    "Performance",
        VAR ActualSales = 'Sales'[Amount]
        VAR TargetSales = 'Sales'[Target]
        VAR Achievement = DIVIDE(ActualSales, TargetSales, 0)
        RETURN Achievement * 100
)
```

### 5. Handle Division by Zero
```dax
DIVIDE(Numerator, Denominator, AlternateResult)
// or
IF(Denominator = 0, 0, Numerator / Denominator)
```

### 6. Optimize Performance
- Filter early in the query
- Use SUMMARIZE instead of GROUPBY when possible
- Limit rows with TOPN when you don't need all data
- Avoid complex nested calculations

### 7. Common Functions Reference

| Function | Purpose | Example |
|----------|---------|---------|
| `SUM()` | Sum values | `SUM('Sales'[Amount])` |
| `AVERAGE()` | Average values | `AVERAGE('Sales'[Amount])` |
| `COUNT()` | Count non-blank | `COUNT('Sales'[OrderID])` |
| `COUNTROWS()` | Count rows | `COUNTROWS('Sales')` |
| `MIN()` | Minimum value | `MIN('Sales'[Date])` |
| `MAX()` | Maximum value | `MAX('Sales'[Date])` |
| `DIVIDE()` | Safe division | `DIVIDE([Sales], [Target], 0)` |
| `IF()` | Conditional | `IF([Sales] > 1000, "High", "Low")` |
| `FILTER()` | Filter rows | `FILTER('Sales', [Amount] > 100)` |
| `CALCULATE()` | Change context | `CALCULATE(SUM('Sales'[Amount]), 'Sales'[Region] = "East")` |

---

## Troubleshooting

### Query Returns No Results
- Check table and column names (case-sensitive!)
- Verify date filters aren't excluding all data
- Test without filters first

### "Column not found" Error
- Ensure column exists in the dataset
- Use `'Table'[Column]` format
- Check for typos in table/column names

### Performance Issues
- Add TOPN to limit results
- Filter data before aggregations
- Avoid SELECT * type queries

### "Invalid query" Error
- Validate DAX syntax
- Check all parentheses are balanced
- Ensure proper quote usage

---

**Created**: 2025-10-17  
**Version**: 1.0  
**For**: Power Automate + Power BI Integration
