from reportlab.pdfgen import canvas

def export_pdf(summary, filename="output.pdf"):
    c = canvas.Canvas(filename)
    c.drawString(100, 750, "Deep Researcher Agent Report")
    c.drawString(100, 730, summary[:1000])  # basic export
    c.save()
    print(f"Report saved as {filename}")
