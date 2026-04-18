# Whistic Trust Center – On-Demand Security Information

This project is a Python-based data scraping solution developed to extract security-related information from the **Whistic Trust Center**.

---
## Important Note
**Before running script you have signup this site :-** https://console.whistic.com/v2/register?_gl=1*lr2zj7*_gcl_au*MTgzMzA5NDM2OC4xNzc2NDk0MjI2*_ga*MTg1OTg0NzM5LjE3NzY0OTQyMjk.*_ga_M04DPY0TKV*czE3NzY0OTQyMjgkbzEkZzEkdDE3NzY0OTQzODEkajYwJGwwJGgw
- then after you can find this request to developer tool :- https://graphql.whisti
- and collect header cookies and replace them into data.py header cookies

---

## 🚀 Project Workflow

### Step 1: Data Extraction
**Script:** `data.py`

This spider is used to extract data from the Whistic Trust Center where information is available in **paginated format**.

**Functionality:**
- Navigates through multiple pages (pagination)
- Extracts required security information
- Stores extracted data into:
  - JSON file  
  - Excel file  

---

## 📦 Requirements

python 
scrapy 
pandas 
requests


