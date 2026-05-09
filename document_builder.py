from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

def create_cyber_risk_strategic_document():
    doc = Document()
    
    # ضبط التنسيق العام والخطوط
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(11)

    # العنوان الرئيسي للمستند
    title = doc.add_heading('Cyber-Human Risk: Strategic Security & Behavioral Analysis', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 1. فلسفة أمن الإنسان (Human-Centric Security)
    doc.add_heading('1. The Human-Centric Security Philosophy', level=1)
    doc.add_paragraph(
        "Modern cybersecurity is not just about patching software; it is about empowering the "
        "human element. This report analyzes the intersection of cognitive security awareness "
        "and digital vulnerability to foster a resilient, humanized workplace."
    )

    # 2. المنهجية والمؤشرات السلوكية
    doc.add_heading('2. Methodology & Behavioral Metrics', level=1)
    doc.add_paragraph(
        "The analysis cross-references 500 security logs with human behavior indicators, "
        "specifically focusing on Phishing Click Rates and Security Training Performance "
        "to identify 'Human Vulnerability' clusters across departments."
    )

    # 3. التحليل المرئي للفجوات الأمنية
    doc.add_heading('3. Visual Security Insights', level=1)
    
    # الرسم الأول: الوعي مقابل القابلية للاختراق
    doc.add_heading('3.1 Security Awareness vs. Phishing Vulnerability', level=2)
    if os.path.exists('figures/training_vs_phishing.png'):
        doc.add_picture('figures/training_vs_phishing.png', width=Inches(5.0))
        doc.add_paragraph(
            "Figure 1: This scatter plot illustrates a strong correlation between training scores "
            "and the likelihood of falling for phishing attempts, highlighting the 'Human Firewall' effect."
        )

    doc.add_page_break()

    # الرسم الثاني: توزيع المخاطر حسب الأقسام
    doc.add_heading('3.2 Departmental Risk Distribution', level=2)
    if os.path.exists('figures/dept_risk_distribution.png'):
        doc.add_picture('figures/dept_risk_distribution.png', width=Inches(5.0))
        doc.add_paragraph(
            "Figure 2: A comparative analysis of risk levels across departments, pinpointing "
            "areas requiring immediate psychological and technical intervention."
        )

    # 4. التوصيات الاستراتيجية للقيادة
    doc.add_heading('4. Strategic Directives for Leadership', level=1)
    doc.add_paragraph(
        "1. Transition from technical enforcement to 'Positive Security Culture'.\n"
        "2. Implement targeted psychological first aid for high-risk departments.\n"
        "3. Integrate AI-driven behavioral monitoring to predict human errors."
    )

    output_path = 'outputs/Cyber_Human_Risk_Strategic_Report.docx'
    doc.save(output_path)
    print(f"Strategic Cyber-Human Word document created at: {output_path}")

if __name__ == "__main__":
    create_cyber_risk_strategic_document()