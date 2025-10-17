# Sample DAX Queries for Power BI Data Extraction

This document provides various DAX query examples you can use in your Power Automate flow to extract different types of data from Power BI.

## Basic Queries

### 1. Get All Data from a Table
```dax
EVALUATE 'TableName'
```

### 2. Get Top N Records
```dax
EVALUATE TOPN(100, 'TableName')
```

### 3. Get Recent Data (Last 7 Days)
```dax
EVALUATE 
FILTER(
    'TableName',
    'TableName'[Date] >= TODAY() - 7
)
```

## Filtered Queries

### 4. Filter by Specific Value
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Region] = "North America"
)
```

### 5. Filter by Multiple Conditions
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Region] = "North America" && 
    'Sales'[Amount] > 1000
)
```

### 6. Filter by Date Range
```dax
EVALUATE 
FILTER(
    'Sales',
    'Sales'[Date] >= DATE(2024, 1, 1) &&
    'Sales'[Date] <= DATE(2024, 12, 31)
)
```

## Aggregated Queries

### 7. Summary by Category
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    'Sales'[Category],
    "Total Sales", SUM('Sales'[Amount]),
    "Count", COUNT('Sales'[OrderID])
)
```

### 8. Monthly Summary
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    'Calendar'[Year],
    'Calendar'[Month],
    "Total Sales", SUM('Sales'[Amount]),
    "Order Count", COUNT('Sales'[OrderID])
)
```

### 9. Top Customers
```dax
EVALUATE 
TOPN(
    10,
    SUMMARIZE(
        'Sales',
        'Customer'[CustomerName],
        "Total Sales", SUM('Sales'[Amount])
    ),
    [Total Sales],
    DESC
)
```

## Advanced Queries

### 10. Year-over-Year Comparison
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        'Sales',
        'Calendar'[Year],
        "Current Year Sales", SUM('Sales'[Amount])
    ),
    "Previous Year Sales", 
    CALCULATE(
        SUM('Sales'[Amount]),
        SAMEPERIODLASTYEAR('Calendar'[Date])
    )
)
```

### 11. Running Total
```dax
EVALUATE 
ADDCOLUMNS(
    'Sales',
    "Running Total",
    CALCULATE(
        SUM('Sales'[Amount]),
        FILTER(
            ALL('Sales'),
            'Sales'[Date] <= EARLIER('Sales'[Date])
        )
    )
)
```

### 12. Percentage of Total
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        'Sales',
        'Product'[Category],
        "Category Sales", SUM('Sales'[Amount])
    ),
    "Percentage of Total",
    DIVIDE(
        [Category Sales],
        CALCULATE(SUM('Sales'[Amount]), ALL('Product'[Category]))
    ) * 100
)
```

## Conditional Queries

### 13. Sales Performance Classification
```dax
EVALUATE 
ADDCOLUMNS(
    'Sales',
    "Performance",
    SWITCH(
        TRUE(),
        'Sales'[Amount] >= 10000, "High",
        'Sales'[Amount] >= 5000, "Medium",
        "Low"
    )
)
```

### 14. Quarterly Data
```dax
EVALUATE 
FILTER(
    ADDCOLUMNS(
        'Sales',
        "Quarter", 
        "Q" & ROUNDUP(MONTH('Sales'[Date]) / 3, 0)
    ),
    [Quarter] = "Q1"
)
```

## Complex Analytical Queries

### 15. Customer Segmentation
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        'Sales',
        'Customer'[CustomerID],
        'Customer'[CustomerName],
        "Total Spent", SUM('Sales'[Amount]),
        "Order Count", COUNT('Sales'[OrderID])
    ),
    "Customer Segment",
    SWITCH(
        TRUE(),
        [Total Spent] >= 50000, "VIP",
        [Total Spent] >= 20000, "Premium",
        [Total Spent] >= 5000, "Regular",
        "Basic"
    )
)
```

### 16. Product Performance with Ranking
```dax
EVALUATE 
ADDCOLUMNS(
    TOPN(
        20,
        SUMMARIZE(
            'Sales',
            'Product'[ProductName],
            "Total Sales", SUM('Sales'[Amount]),
            "Units Sold", SUM('Sales'[Quantity])
        ),
        [Total Sales],
        DESC
    ),
    "Rank", 
    RANKX(
        ALL('Product'[ProductName]),
        [Total Sales],
        ,
        DESC
    )
)
```

### 17. Trend Analysis
```dax
EVALUATE 
ADDCOLUMNS(
    SUMMARIZE(
        'Sales',
        'Calendar'[Date],
        "Daily Sales", SUM('Sales'[Amount])
    ),
    "7-Day Moving Average",
    AVERAGEX(
        DATESINPERIOD(
            'Calendar'[Date],
            EARLIER('Calendar'[Date]),
            -6,
            DAY
        ),
        [Daily Sales]
    )
)
```

## Data Quality Queries

### 18. Check for Missing Values
```dax
EVALUATE 
SUMMARIZE(
    'Sales',
    "Total Records", COUNTROWS('Sales'),
    "Missing Customer", COUNTBLANK('Sales'[CustomerID]),
    "Missing Amount", COUNTBLANK('Sales'[Amount]),
    "Missing Date", COUNTBLANK('Sales'[Date])
)
```

### 19. Duplicate Detection
```dax
EVALUATE 
FILTER(
    ADDCOLUMNS(
        'Sales',
        "Duplicate Count",
        CALCULATE(
            COUNTROWS('Sales'),
            ALLEXCEPT('Sales', 'Sales'[OrderID])
        )
    ),
    [Duplicate Count] > 1
)
```

## Usage Tips

1. **Replace Table Names**: Change 'TableName', 'Sales', 'Customer', etc. to your actual table names
2. **Adjust Column Names**: Update column references to match your data model
3. **Modify Filters**: Adjust date ranges, values, and conditions based on your needs
4. **Test Queries**: Always test queries in Power BI Desktop first
5. **Performance**: Use TOPN() to limit results for better performance
6. **Date Handling**: Ensure date columns are properly formatted in your model

## Query Optimization

- Use `TOPN()` instead of `FILTER()` when you only need the top records
- Avoid using `ALL()` unnecessarily as it can impact performance
- Use specific column references instead of entire tables when possible
- Consider using variables for complex calculations that are used multiple times

## Error Handling

Common errors and solutions:
- **Column not found**: Check column names and table relationships
- **Data type mismatch**: Ensure proper data types in comparisons
- **Circular dependency**: Review calculated columns and measures
- **Memory issues**: Limit result sets with TOPN() or filters