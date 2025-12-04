import matplotlib.pyplot as plt
from fpdf import FPDF

pdf = FPDF(orientation='P', format='A4', unit='pt')
pdf.add_page()
pdf.image('OIP.jpg', h=100, w=100, x=500)

# ------------------- Company Header -------------------
pdf.set_font('Times', 'B', 18)
pdf.cell(0, 25, 'Apex Growth Capital', ln=1, align='C')
pdf.ln(10)

# ------------------- Headquarters -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Headquarters:', ln=1)

pdf.set_font('Times', '', 14)
pdf.cell(0, 18, 'Toronto, Ontario, Canada', ln=1)
pdf.ln(10)

# ------------------- Global Offices -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Global Offices:', ln=1)

pdf.set_font('Times', '', 14)
pdf.cell(0, 18, '* New York, USA', ln=1)
pdf.cell(0, 18, '* London, UK', ln=1)
pdf.cell(0, 18, '* Singapore', ln=1)
pdf.ln(10)

# ------------------- Assets Under Management -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Assets Under Management (AUM):', ln=1)

pdf.set_font('Times', '', 14)
pdf.cell(0, 18, '$8.4 billion USD (as of 2025)', ln=1)
pdf.ln(10)

# ------------------- Investment Strategy -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Investment Strategy:', ln=1)

pdf.set_font('Times', '', 14)
pdf.multi_cell(0, 18,
    'Apex Growth Capital specializes in Long/Short Equity, Global Macro '
    'Strategies, Quantitative Trading Models, Event-Driven Investments, '
    'and Alternative Assets including commodities and private credit.'
)
pdf.ln(10)

# ------------------- Mission Statement -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Mission Statement:', ln=1)

pdf.set_font('Times', '', 14)
pdf.multi_cell(0, 18,
    '"To deliver consistent, risk-adjusted returns through disciplined '
    'research, advanced analytics, and innovative investment strategies."'
)
pdf.ln(10)

# ------------------- Sustainability & ESG Initiatives -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Sustainability & ESG:', ln=1)
pdf.set_font('Times', '', 14)
pdf.multi_cell(0, 18,
    'Apex Growth Capital integrates ESG (Environmental, Social, and Governance) '
    'criteria into its investment process, promoting sustainable growth and responsible '
    'investing practices.'
)
pdf.ln(10)

# ------------------- Technology & Innovation -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Technology & Innovation:', ln=1)
pdf.set_font('Times', '', 14)
pdf.multi_cell(0, 18,
    'The firm leverages state-of-the-art trading platforms, AI-driven analytics, '
    'and real-time risk management systems to maintain competitive advantage in '
    'global markets.'
)
pdf.ln(10)

# ------------------- Key Executives -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Key Executives:', ln=1)

pdf.set_font('Times', '', 14)
pdf.cell(0, 18, '* James Morgan ,  CEO & Chief Investment Officer', ln=1)
pdf.cell(0, 18, '* Emily Zhang ,  Head of Quantitative Research', ln=1)
pdf.cell(0, 18, '* Michael Thompson ,  Portfolio Manager (Global Macro)', ln=1)
pdf.cell(0, 18, '* Sofia Reyes ,  Chief Risk Officer', ln=1)
pdf.cell(0, 18, '* Daniel Brooks ,  Director, Investor Relations', ln=1)
pdf.ln(10)

# ------------------- Client Base -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Client Base:', ln=1)

pdf.set_font('Times', '', 14)
pdf.cell(0, 18, '* Pension Funds', ln=1)
pdf.cell(0, 18, '* High-Net-Worth Individuals', ln=1)
pdf.cell(0, 18, '* Family Offices', ln=1)
pdf.cell(0, 18, '* Institutional Investors', ln=1)
pdf.cell(0, 18, '* Endowments & Foundations', ln=1)
pdf.ln(10)

# ------------------- Performance Highlights -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Performance Highlights:', ln=1)

pdf.set_font('Times', '', 14)
pdf.cell(0, 18, '* 2022: +7.8%', ln=1)
pdf.cell(0, 18, '* 2023: +12.1%', ln=1)
pdf.cell(0, 18, '* 2024: +9.4%', ln=1)
pdf.cell(0, 18, '* YTD 2025: +4.6%', ln=1)
pdf.ln(10)

# ------------------- Compliance -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Compliance & Regulation:', ln=1)

pdf.set_font('Times', '', 14)
pdf.cell(0, 18, '* Ontario Securities Commission (OSC)', ln=1)
pdf.cell(0, 18, '* U.S. Securities and Exchange Commission (SEC)', ln=1)
pdf.cell(0, 18, '* UK Financial Conduct Authority (FCA)', ln=1)
pdf.ln(10)

# ------------------- Risk Management -------------------
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 20, 'Risk Management Approach:', ln=1)

pdf.set_font('Times', '', 14)
pdf.multi_cell(0, 18,
    'Apex Growth Capital uses real-time exposure monitoring, multi-factor '
    'stress testing, quantitative risk scoring, and automated stop-loss '
    'frameworks to manage risk.'
)
pdf.ln(10)

# ------------------- Performance Graph -------------------
# Generate a small performance bar chart
years = ['2022', '2023', '2024', 'YTD 2025']
returns = [7.8, 12.1, 9.4, 4.6]

plt.figure(figsize=(4,2))
plt.bar(years, returns, color='skyblue')
plt.title('Annual Performance (%)')
plt.ylabel('% Return')
plt.tight_layout()
plt.savefig('performance_graph.png')
plt.close()

# Add the graph to the PDF
pdf.image('performance_graph.png', w=400, h=200, x=80)
pdf.ln(50)  # adjust spacing after the graph

# ------------------ Contact -------------------
pdf.set_font('Times', '', 14)
pdf.cell(0, 18, 'Apex Growth Capital', ln=1)
pdf.cell(0, 18, '1200 Bay Street, Suite 2300', ln=1)
pdf.cell(0, 18, 'Toronto, ON M5R 2A5, Canada', ln=1)
pdf.cell(0, 18, 'Phone: +1 (416) 555-9824', ln=1)
pdf.cell(0, 18, 'Email: info@apexgrowthcapital.com', ln=1)
pdf.cell(0, 18, 'Website: www.apexgrowthcapital.com', ln=1)

# ------------------- Save PDF -------------------
pdf.output('Apex_Growth_Capital_Profile_with_Graph.pdf')
