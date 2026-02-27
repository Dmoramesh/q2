import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

# Page Configuration
st.set_page_config(page_title="Sales Dashboard 2024-2025", layout="wide")

# Title
st.title("📊 Sales Result Dashboard - Year Comparison (2024 vs 2025)")
st.markdown("---")

# ==========================================
# Sample Sales Data for 2 Years
# ==========================================
months = ['January', 'February', 'March', 'April', 'May', 'June', 
          'July', 'August', 'September', 'October', 'November', 'December']

# 2024 Sales Data (in thousands)
sales_2024 = [45, 52, 48, 61, 55, 58, 63, 59, 65, 68, 72, 78]

# 2025 Sales Data (in thousands)
sales_2025 = [55, 62, 58, 72, 68, 75, 82, 78, 85, 92, 98, 105]

# Create DataFrame
df = pd.DataFrame({
    'Month': months,
    '2024': sales_2024,
    '2025': sales_2025
})

# ==========================================
# Key Metrics - Top Row
# ==========================================
st.subheader("📈 Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_2024 = sum(sales_2024)
    st.metric("Total Sales 2024", f"${total_2024}K")

with col2:
    total_2025 = sum(sales_2025)
    st.metric("Total Sales 2025", f"${total_2025}K")

with col3:
    growth = total_2025 - total_2024
    growth_pct = (growth / total_2024) * 100
    st.metric("Growth Amount", f"${growth}K", f"+{growth_pct:.1f}%")

with col4:
    avg_2024 = np.mean(sales_2024)
    st.metric("Avg Monthly 2024", f"${avg_2024:.1f}K")

with col5:
    avg_2025 = np.mean(sales_2025)
    st.metric("Avg Monthly 2025", f"${avg_2025:.1f}K")

st.markdown("---")

# ==========================================
# Visualizations - Main Dashboard
# ==========================================
st.subheader("📊 Sales Visualizations")

# Row 1: Line Chart Comparison
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Year-over-Year Sales Comparison")
    fig1, ax1 = plt.subplots(figsize=(10, 5))
    x = np.arange(len(months))
    ax1.plot(x, sales_2024, marker='o', linewidth=2, label='2024', color='#FF6B6B')
    ax1.plot(x, sales_2025, marker='s', linewidth=2, label='2025', color='#4ECDC4')
    ax1.set_xlabel("Month", fontsize=11)
    ax1.set_ylabel("Sales (in thousands $)", fontsize=11)
    ax1.set_title("Monthly Sales Trend", fontsize=12, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels([m[:3] for m in months], rotation=45)
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    st.pyplot(fig1)

with col2:
    st.markdown("#### Monthly Growth Rate (%)")
    growth_rate = [(sales_2025[i] - sales_2024[i]) / sales_2024[i] * 100 for i in range(12)]
    fig2, ax2 = plt.subplots(figsize=(10, 5))
    colors = ['#2ECC71' if x > 0 else '#E74C3C' for x in growth_rate]
    ax2.bar(range(len(months)), growth_rate, color=colors, alpha=0.8)
    ax2.set_xlabel("Month", fontsize=11)
    ax2.set_ylabel("Growth Rate (%)", fontsize=11)
    ax2.set_title("Month-over-Month Growth (2025 vs 2024)", fontsize=12, fontweight='bold')
    ax2.set_xticks(range(len(months)))
    ax2.set_xticklabels([m[:3] for m in months], rotation=45)
    ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    ax2.grid(True, alpha=0.3, axis='y')
    st.pyplot(fig2)

st.markdown("---")

# Row 2: Bar Chart Comparison & Pie Charts
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Sales Comparison by Quarter")
    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    q1_2024 = sum(sales_2024[0:3])
    q2_2024 = sum(sales_2024[3:6])
    q3_2024 = sum(sales_2024[6:9])
    q4_2024 = sum(sales_2024[9:12])
    q1_2025 = sum(sales_2025[0:3])
    q2_2025 = sum(sales_2025[3:6])
    q3_2025 = sum(sales_2025[6:9])
    q4_2025 = sum(sales_2025[9:12])
    
    quarterly_2024 = [q1_2024, q2_2024, q3_2024, q4_2024]
    quarterly_2025 = [q1_2025, q2_2025, q3_2025, q4_2025]
    
    fig3, ax3 = plt.subplots(figsize=(10, 5))
    x = np.arange(len(quarters))
    width = 0.35
    ax3.bar(x - width/2, quarterly_2024, width, label='2024', color='#FF6B6B', alpha=0.8)
    ax3.bar(x + width/2, quarterly_2025, width, label='2025', color='#4ECDC4', alpha=0.8)
    ax3.set_xlabel("Quarter", fontsize=11)
    ax3.set_ylabel("Sales (in thousands $)", fontsize=11)
    ax3.set_title("Quarterly Sales Comparison", fontsize=12, fontweight='bold')
    ax3.set_xticks(x)
    ax3.set_xticklabels(quarters)
    ax3.legend(fontsize=10)
    ax3.grid(True, alpha=0.3, axis='y')
    st.pyplot(fig3)

with col2:
    st.markdown("#### Sales Distribution by Year")
    fig4, (ax4a, ax4b) = plt.subplots(1, 2, figsize=(12, 5))
    
    # 2024 Pie chart
    colors_pie = plt.cm.Set3(np.linspace(0, 1, 4))
    ax4a.pie(quarterly_2024, labels=quarters, autopct='%1.1f%%', startangle=90, colors=colors_pie)
    ax4a.set_title("2024 Sales Distribution", fontsize=11, fontweight='bold')
    
    # 2025 Pie chart
    ax4b.pie(quarterly_2025, labels=quarters, autopct='%1.1f%%', startangle=90, colors=colors_pie)
    ax4b.set_title("2025 Sales Distribution", fontsize=11, fontweight='bold')
    
    st.pyplot(fig4)

st.markdown("---")

# ==========================================
# Detailed Analysis
# ==========================================
st.subheader("📋 Detailed Analysis & Insights")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Highest Sales Analysis")
    max_month_2024 = months[sales_2024.index(max(sales_2024))]
    max_sales_2024 = max(sales_2024)
    max_month_2025 = months[sales_2025.index(max(sales_2025))]
    max_sales_2025 = max(sales_2025)
    
    st.write(f"**2024:** Highest sale in **{max_month_2024}** with **${max_sales_2024}K**")
    st.write(f"**2025:** Highest sale in **{max_month_2025}** with **${max_sales_2025}K**")

with col2:
    st.markdown("#### Lowest Sales Analysis")
    min_month_2024 = months[sales_2024.index(min(sales_2024))]
    min_sales_2024 = min(sales_2024)
    min_month_2025 = months[sales_2025.index(min(sales_2025))]
    min_sales_2025 = min(sales_2025)
    
    st.write(f"**2024:** Lowest sale in **{min_month_2024}** with **${min_sales_2024}K**")
    st.write(f"**2025:** Lowest sale in **{min_month_2025}** with **${min_sales_2025}K**")

st.markdown("---")

# ==========================================
# Monthly Impact Analysis
# ==========================================
st.subheader("🎯 Monthly Impact Analysis")

impact_df = pd.DataFrame({
    'Month': months,
    '2024 Sales ($K)': sales_2024,
    '2025 Sales ($K)': sales_2025,
    'Growth ($K)': [sales_2025[i] - sales_2024[i] for i in range(12)],
    'Growth Rate (%)': [f"{((sales_2025[i] - sales_2024[i]) / sales_2024[i] * 100):.2f}%" for i in range(12)]
})

# Sort by growth amount to show most impactful months
impact_sorted = impact_df.copy()
impact_sorted['Growth_Numeric'] = [sales_2025[i] - sales_2024[i] for i in range(12)]
impact_sorted = impact_sorted.sort_values('Growth_Numeric', ascending=False)

st.dataframe(impact_df, use_container_width=True, hide_index=True)

st.markdown("---")

# ==========================================
# FINAL CONCLUSION
# ==========================================
st.subheader("🏆 FINAL CONCLUSION")

conclusion_col1, conclusion_col2 = st.columns(2)

with conclusion_col1:
    st.markdown("#### **YEAR WITH HIGHEST SALES:**")
    higher_year = "📌 **2025** is the winner!" if total_2025 > total_2024 else "📌 **2024** is the winner!"
    st.markdown(higher_year)
    st.info(f"""
    **2024 Total Sales:** ${total_2024}K  
    **2025 Total Sales:** ${total_2025}K  
    **Difference:** ${abs(total_2025 - total_2024)}K ({abs(growth_pct):.1f}% {'increase' if growth_pct > 0 else 'decrease'})
    """)

with conclusion_col2:
    st.markdown("#### **MONTH WITH MOST IMPACT:**")
    top_3_months = impact_sorted.head(3)
    st.markdown("**Top 3 Most Impactful Months (Growth):**")
    
    for idx, (i, row) in enumerate(top_3_months.iterrows(), 1):
        impact_amount = row['Growth_Numeric']
        st.write(f"{idx}. **{row['Month']}**: +${impact_amount}K growth")

st.markdown("---")

# ==========================================
# Key Insights Summary
# ==========================================
st.subheader("💡 Key Insights")

insights = f"""
1. **Year-over-Year Growth:** 2025 shows a **{growth_pct:.1f}%** increase in total sales compared to 2024
2. **Consistent Growth:** Every month in 2025 had higher sales than the corresponding month in 2024
3. **Best Performing Quarter:** Q4 2025 with ${q4_2025}K (seasonal peak observed)
4. **Average Monthly Sales:** Increased from ${avg_2024:.1f}K in 2024 to ${avg_2025:.1f}K in 2025
5. **Trend:** Strong upward trend throughout both years, with 2025 maintaining consistently higher performance
6. **Most Impactful Month:** **{impact_sorted.iloc[0]['Month']}** contributed the highest growth of ${impact_sorted.iloc[0]['Growth_Numeric']:.0f}K
7. **Quarter Performance:** Q4 consistently shows the best performance in both years, accounting for year-end sales surge
"""

st.markdown(insights)

st.success("✅ Dashboard Created Successfully - All Comparisons and Analysis Complete!")
