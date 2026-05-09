import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def create_cyber_risk_visuals():
    # تحميل البيانات المعالجة
    df = pd.read_csv('data/processed_cyber_risk.csv')
    
    # ضبط السمة الجمالية
    sns.set_theme(style="darkgrid")
    
    # 1. الرسم الأول: العلاقة بين وعي الموظف (التدريب) وقابليته للاختراق (التصيد)
    plt.figure(figsize=(10, 6))
    scatter = sns.scatterplot(data=df, x='Security_Training_Score', y='Phishing_Click_Rate', 
                              hue='Risk_Level', palette='RdYlGn_r', alpha=0.6)
    plt.title('Security Awareness vs. Phishing Vulnerability')
    plt.xlabel('Security Training Score (0-100)')
    plt.ylabel('Phishing Click Rate (0-1)')
    plt.savefig('figures/training_vs_phishing.png')
    plt.close()
    
    # 2. الرسم الثاني: توزيع مستويات الخطر عبر الأقسام
    plt.figure(figsize=(12, 7))
    risk_dist = pd.crosstab(df['Department'], df['Risk_Level'])
    # ترتيب الأقسام حسب نسبة الخطر "Critical"
    risk_dist = risk_dist.reindex(risk_dist['Critical'].sort_values(ascending=False).index)
    
    risk_dist.plot(kind='bar', stacked=True, color=['#e74c3c', '#f1c40f', '#2ecc71'], figsize=(12, 7))
    plt.title('Distribution of Cyber-Human Risk Levels by Department')
    plt.ylabel('Number of Employees')
    plt.xlabel('Department')
    plt.legend(title='Risk Level')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('figures/dept_risk_distribution.png')
    plt.close()
    
    print("Cyber-Human risk visualizations generated in figures/ folder.")

if __name__ == "__main__":
    create_cyber_risk_visuals()