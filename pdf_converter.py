from fpdf import FPDF
import os

class CyberRiskPDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Cyber-Human Risk & Behavioral Analysis Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_cyber_pdf_report():
    pdf = CyberRiskPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=11)

    # 1. الرؤية الأمنية الشمولية
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "1. The Human-Centric Security Model", 0, 1)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, (
        "In the digital landscape of 2026, the human element remains both the greatest "
        "vulnerability and the strongest defense. This report quantifies the correlation "
        "between psychological readiness (training) and technical vulnerability (phishing), "
        "aiming to build a more resilient and humanized digital ecosystem."
    ))
    pdf.ln(5)

    # 2. المنهجية المتبعة
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "2. Analytical Methodology", 0, 1)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, (
        "The analysis utilized 500 security logs and employee performance metrics. "
        "By calculating a 'Human Risk Score' based on phishing interactions and security "
        "awareness scores, we pinpointed high-risk behavioral patterns across the organization."
    ))
    pdf.ln(5)

    # 3. التحليل المرئي - الفجوة التدريبية
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "3. Visual Risk Assessment", 0, 1)
    
    if os.path.exists('figures/training_vs_phishing.png'):
        pdf.image('figures/training_vs_phishing.png', x=20, w=160)
        pdf.ln(2)
        pdf.set_font("Arial", 'I', 10)
        pdf.cell(0, 10, "Chart 1: Correlation between Security Training and Phishing Susceptibility.", 0, 1, 'C')

    pdf.add_page()

    # 3. التحليل المرئي - توزيع مخاطر الأقسام
    if os.path.exists('figures/dept_risk_distribution.png'):
        pdf.image('figures/dept_risk_distribution.png', x=20, w=160)
        pdf.ln(2)
        pdf.set_font("Arial", 'I', 10)
        pdf.cell(0, 10, "Chart 2: Departmental breakdown of critical cyber-human risk levels.", 0, 1, 'C')

    # 4. التوصيات الاستراتيجية
    pdf.ln(10)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "4. Strategic Directives for Resilience", 0, 1)
    pdf.set_font("Arial", size=11)
    pdf.multi_cell(0, 8, (
        "- Institutionalize a 'Human Firewall' culture through continuous micro-learning.\n"
        "- Deploy psychological first aid in departments facing high digital stress.\n"
        "- Leverage behavioral analytics to create personalized security awareness paths."
    ))

    output_path = 'outputs/Cyber_Human_Risk_Strategic_Report.pdf'
    pdf.output(output_path)
    print(f"Strategic Cyber-Human PDF generated successfully at: {output_path}")

if __name__ == "__main__":
    create_cyber_pdf_report()