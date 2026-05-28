from fpdf import FPDF
import datetime

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Diabetes Risk Assessment Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_report(patient_data, prediction_result, recommendations, output_path):
    """
    Generates a PDF report summarizing the diabetes risk assessment.
    """
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font('Arial', '', 12)

    # Patient Information
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Patient Information', 0, 1)
    pdf.set_font('Arial', '', 12)
    for key, value in patient_data.items():
        pdf.cell(0, 10, f'{key.capitalize().replace("_", " ")}: {value}', 0, 1)
    pdf.ln(10)

    # Prediction Results
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Prediction Results', 0, 1)
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, f"Prediction: {prediction_result['prediction']}", 0, 1)
    pdf.cell(0, 10, f"Risk Level: {prediction_result['risk_level']}", 0, 1)
    pdf.cell(0, 10, f"Risk Percentage: {prediction_result['risk_percentage']:.2f}%", 0, 1)
    pdf.ln(10)

    # Recommendations
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Recommendations', 0, 1)
    pdf.set_font('Arial', '', 12)
    for rec in recommendations:
        pdf.multi_cell(0, 10, f"- {rec}")
    pdf.ln(10)

    # Disclaimer
    pdf.set_font('Arial', 'I', 10)
    pdf.multi_cell(0, 10, "Disclaimer: This tool is for educational and informational purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment.")

    pdf.output(output_path)
