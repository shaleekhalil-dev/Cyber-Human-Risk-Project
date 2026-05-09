import pandas as pd
import numpy as np

def generate_cyber_risk_data():
    np.random.seed(55)
    n_records = 500
    
    # محاكاة بيانات الموظفين والمخاطر
    data = {
        'EmployeeID': np.random.randint(100, 999, size=n_records),
        'Department': np.random.choice(['IT', 'HR', 'Operations', 'Finance', 'Support'], size=n_records),
        'Access_Attempts': np.random.randint(1, 50, size=n_records), # محاولات دخول
        'Failed_Logins': np.random.randint(0, 15, size=n_records), # محاولات فاشلة
        'Phishing_Click_Rate': np.random.uniform(0, 1, size=n_records).round(2), # معدل الضغط على روابط مشبوهة
        'Security_Training_Score': np.random.randint(40, 100, size=n_records) # درجة الوعي الأمني
    }
    
    df = pd.DataFrame(data)
    
    # حساب "معامل الخطر البشري" (Human Risk Factor)
    # المعادلة: (معدل ضغط الروابط عالي + درجة تدريب منخفضة = خطر مرتفع)
    df['Risk_Score'] = (df['Phishing_Click_Rate'] * 70 + (100 - df['Security_Training_Score']) * 0.3).round(2)
    
    df.to_csv('data/cyber_human_risk_data.csv', index=False)
    print(f"Cyber-Human risk data for {n_records} records generated successfully.")

if __name__ == "__main__":
    generate_cyber_risk_data()