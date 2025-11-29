# Retail Sales EDA Advanced

## توضیح پروژه
این پروژه یک **EDA پیشرفته روی دیتاست فروشگاه‌ها (Superstore)** است.  
هدف پروژه تحلیل داده‌های فروش، استخراج KPIهای مهم و ارائه Insights عملی برای مدیران فروش است.

## ساختار پروژه

.gitignoreretail-sales-eda-advanced/
├── data/
│ └── raw_superstore.csv
├── notebooks/
│ └── 01_retail_sales_eda_advanced.py
├── outputs/
│ └── eda_advanced_output.csv
├── README.md
└── .gitignore


## ویژگی‌ها
- تحلیل KPIهای کلی: Total Sales, Profit, AOV, Profit Margin  
- تحلیل بر اساس Region و City  
- Top 5 Sub-Category و Product  
- Trend Analysis ماهانه و فصلی  
- نمودارهای حرفه‌ای با Matplotlib و Seaborn  
- آماده‌سازی خروجی CSV برای تحلیل‌های بعدی  

## نحوه اجرا
1. Python 3.10+ نصب کنید  
2. نصب کتابخانه‌های لازم:
```bash
pip install pandas numpy matplotlib seaborn

3. اجرای فایل Python:
python notebooks/01_retail_sales_eda_advanced.py
