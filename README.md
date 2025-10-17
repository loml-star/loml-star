# Power Automate + Power BI Email Integration Solution

<h1 align="center">📊 Automated Power BI Data Reporting via Email</h1>

<p align="center">
  <strong>Extract data from Power BI → Transform it → Send beautifully formatted tables via email</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Power_Automate-0066FF?style=for-the-badge&logo=power-automate&logoColor=white" alt="Power Automate"/>
  <img src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=power-bi&logoColor=black" alt="Power BI"/>
  <img src="https://img.shields.io/badge/Office_365-D83B01?style=for-the-badge&logo=microsoft-office&logoColor=white" alt="Office 365"/>
</p>

---

## 🚀 Quick Links

| Document | Description | Time to Read |
|----------|-------------|--------------|
| **[QUICK-START.md](QUICK-START.md)** | ⚡ Get started in 15 minutes | 5 min |
| **[SETUP-GUIDE.md](SETUP-GUIDE.md)** | 📚 Complete setup instructions | 15 min |
| **[TRANSFORMATION-EXAMPLES.md](TRANSFORMATION-EXAMPLES.md)** | 🔧 Data transformation guide | 20 min |
| **[SAMPLE-DAX-QUERIES.md](SAMPLE-DAX-QUERIES.md)** | 📊 Ready-to-use DAX queries | 10 min |
| **[WORKFLOW-DIAGRAM.md](WORKFLOW-DIAGRAM.md)** | 🔄 Visual workflow diagrams | 10 min |
| **[PROJECT-README.md](PROJECT-README.md)** | 📖 Detailed project overview | 15 min |

---

## 💡 What This Solution Does

This repository contains a complete **Power Automate** solution that:

1. ✅ **Connects to Power BI** datasets automatically
2. ✅ **Queries data** using DAX (Data Analysis Expressions)
3. ✅ **Transforms data** with formatting, calculations, and conditional logic
4. ✅ **Creates HTML tables** with professional styling
5. ✅ **Sends email reports** on a schedule or on-demand

---

## 🎯 Perfect For

- 📈 **Daily sales reports** to your team
- 📊 **Weekly performance dashboards** for management
- 🚨 **Alert notifications** for critical metrics
- 📦 **Inventory status reports** for operations
- 💼 **Executive summaries** with key KPIs
- 👥 **Customer insights** and analytics

---

## ⚡ Quick Start (3 Simple Steps)

### 1. Get Your Power BI IDs
```
Workspace ID: Found in Power BI URL after /groups/
Dataset ID: Found in dataset settings URL
```

### 2. Create Flow in Power Automate
```
1. New Flow → Scheduled
2. Add "Run a query against a dataset" (Power BI)
3. Add "Create HTML table"
4. Add "Send an email (V2)"
```

### 3. Test & Schedule
```
Click Test → Check email → Save & Schedule
```

**Full instructions:** [QUICK-START.md](QUICK-START.md)

---

## 📂 Repository Contents

### Core Files

- **PowerAutomate-PowerBI-Email-Flow.json** - Flow definition reference
- **QUICK-START.md** - 15-minute getting started guide
- **SETUP-GUIDE.md** - Comprehensive setup documentation
- **TRANSFORMATION-EXAMPLES.md** - Data transformation expressions
- **SAMPLE-DAX-QUERIES.md** - Ready-to-use DAX query library
- **WORKFLOW-DIAGRAM.md** - Visual flow diagrams
- **PROJECT-README.md** - Detailed project documentation

---

## 🎨 Sample Output

Your emails will look like this:

```
┌─────────────────────────────────────────┐
│  📊 Power BI Data Report                │
│  ═══════════════════════════════════    │
│                                         │
│  Report Date: October 17, 2025          │
│  Total Records: 25                      │
│                                         │
│  ┌──────────┬──────────┬─────────┐     │
│  │ Product  │ Sales    │ Status  │     │
│  ├──────────┼──────────┼─────────┤     │
│  │ Laptop   │ $1,245   │ 🟢 High │     │
│  │ Mouse    │ $45      │ 🟡 Low  │     │
│  └──────────┴──────────┴─────────┘     │
│                                         │
│  Automated by Power Automate            │
└─────────────────────────────────────────┘
```

---

## 🛠️ Technologies Used

- **Power Automate** - Workflow automation
- **Power BI** - Data source and analytics
- **DAX** - Query language for Power BI
- **Office 365 Outlook** - Email delivery
- **HTML/CSS** - Email formatting

---

## 📖 Learning Path

1. **Beginner**: Start with [QUICK-START.md](QUICK-START.md)
2. **Intermediate**: Explore [TRANSFORMATION-EXAMPLES.md](TRANSFORMATION-EXAMPLES.md)
3. **Advanced**: Study [SAMPLE-DAX-QUERIES.md](SAMPLE-DAX-QUERIES.md)
4. **Expert**: Review [WORKFLOW-DIAGRAM.md](WORKFLOW-DIAGRAM.md)

---

## 🎓 Who This Is For

- **Business Analysts** - Automate reporting workflows
- **Data Engineers** - Schedule data delivery
- **BI Developers** - Extend Power BI capabilities
- **IT Professionals** - Create automated alerts
- **Managers** - Get regular insights delivered

---

## ✨ Key Features

✅ **Scheduled Automation** - Run daily, weekly, or monthly  
✅ **Professional Styling** - Beautiful HTML email templates  
✅ **Data Transformations** - Format currency, dates, add calculations  
✅ **Conditional Logic** - Highlight important data automatically  
✅ **DAX Queries** - Filter and aggregate at source  
✅ **Multiple Recipients** - Send to teams or individuals  
✅ **Error Handling** - Robust error management  
✅ **Scalable** - Works with datasets of any size  

---

## 🚀 Get Started Now

**New to this?** → [QUICK-START.md](QUICK-START.md)  
**Need help?** → [SETUP-GUIDE.md](SETUP-GUIDE.md)  
**Want examples?** → [TRANSFORMATION-EXAMPLES.md](TRANSFORMATION-EXAMPLES.md)

---

## 📞 Resources

- [Power Automate Documentation](https://docs.microsoft.com/power-automate)
- [Power BI Documentation](https://docs.microsoft.com/power-bi)
- [DAX Guide](https://dax.guide)
- [Expression Reference](https://docs.microsoft.com/azure/logic-apps/workflow-definition-language-functions-reference)

---

## 🤝 About the Author

<h3 align="center">Hi 👋, I'm Zelin</h3>
<p align="center">A passionate business analyst from China</p>

- 🔭 Currently working on end-to-end business analysis solutions (ETL with SQL/Python → Power BI visualization)
- 🌱 Learning Industry 4.0, Machine Learning, and Operations Management (MSc in Industry Transformation Management)
- 👯 Open to collaborate on data analytics, supply chain optimization, and ML projects
- 💬 Ask me about: Data Analytics, Business Intelligence, Python, SQL, Power BI, Supply Chain Management
- 📫 Reach me: **zelin.duan@edu.escp.eu**
- ⚡ Fun fact: **Chai is better than coffee**

<h3 align="left">Languages and Tools:</h3>
<p align="left">
  <a href="https://www.python.org" target="_blank" rel="noreferrer"> 
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="python" width="40" height="40"/> 
  </a>
  <a href="https://pandas.pydata.org/" target="_blank" rel="noreferrer"> 
    <img src="https://raw.githubusercontent.com/devicons/devicon/2ae2a900d2f041da66e950e4d48052658d850630/icons/pandas/pandas-original.svg" alt="pandas" width="40" height="40"/> 
  </a>
  <a href="https://www.microsoft.com/en-us/sql-server" target="_blank" rel="noreferrer"> 
    <img src="https://www.svgrepo.com/show/303229/microsoft-sql-server-logo.svg" alt="mssql" width="40" height="40"/> 
  </a>
  <a href="https://www.postgresql.org" target="_blank" rel="noreferrer"> 
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/postgresql/postgresql-original-wordmark.svg" alt="postgresql" width="40" height="40"/> 
  </a>
  <a href="https://www.figma.com/" target="_blank" rel="noreferrer"> 
    <img src="https://www.vectorlogo.zone/logos/figma/figma-icon.svg" alt="figma" width="40" height="40"/> 
  </a>
</p>

---

<p align="center">
  <strong>⭐ If you find this solution helpful, please star this repository!</strong>
</p>

<p align="center">
  Made with ❤️ for the Power Platform community
</p>
