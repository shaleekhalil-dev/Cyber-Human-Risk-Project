import pandas as pd

def process_cyber_risk_data():
    # تحميل البيانات المولدة
    df = pd.read_csv('data/cyber_human_risk_data.csv')
    
    # 1. تصنيف مستويات الخطر (Risk Categorization)
    # نستخدم مقياساً من 3 مستويات بناءً على الـ Risk_Score
    def categorize_risk(score):
        if score > 70: return 'Critical'
        elif score > 40: return 'Elevated'
        else: return 'Low'
    
    df['Risk_Level'] = df['Risk_Score'].apply(categorize_risk)
    
    # 2. تحليل الأقسام: أي قسم هو الأكثر عرضة للاختراق البشري؟
    dept_risk = df.groupby('Department').agg({
        'Risk_Score': 'mean',
        'Phishing_Click_Rate': 'mean',
        'Security_Training_Score': 'mean'
    }).sort_values(by='Risk_Score', ascending=False)
    
    # 3. تحديد "الأهداف السهلة" (High Risk & High Access)
    # الموظفون الذين لديهم صلاحيات دخول عالية ولكن وعيهم الأمني منخفض
    critical_employees = df[(df['Risk_Level'] == 'Critical') & (df['Access_Attempts'] > 30)]
    
    # 4. حفظ النتائج والملخص الاستراتيجي
    df.to_csv('data/processed_cyber_risk.csv', index=False)
    
    summary = f"""
    Cyber-Human Risk Strategic Assessment
    =====================================
    Total Records Analyzed: {len(df)}
    Overall Organization Risk Score: {df['Risk_Score'].mean():.2f}
    
    Departmental Risk Ranking:
    {dept_risk.to_string()}
    
    Critical Vulnerabilities Identified:
    - Number of High-Risk Employees: {len(df[df['Risk_Level'] == 'Critical'])}
    - Employees with Critical Risk & High Access: {len(critical_employees)}
    
    Recommendation:
    The {dept_risk.index[0]} department requires immediate Psychological First Aid and Security Awareness Training.
    """
    
    with open('outputs/cyber_risk_summary.txt', 'w', encoding='utf-8') as f:
        f.write(summary)
        
    print("Cyber-Human risk processing complete. Strategic hotspots identified.")

if __name__ == "__main__":
    process_cyber_risk_data()