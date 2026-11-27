#!/usr/bin/env python3
"""PDF generator from JSON spec using reportlab platypus."""
import json
import sys
from pathlib import Path

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
except ImportError as e:
    print(json.dumps({"error": f"Missing dependency: {e}"}))
    sys.exit(1)


def create_pdf(spec: dict, output_path: str):
    """Create PDF from JSON spec."""
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
    )
    
    styles = getSampleStyleSheet()
    
    # Modify existing styles
    styles['Heading1'].textColor = colors.darkblue
    styles['Heading1'].spaceAfter = 12
    styles['Heading2'].textColor = colors.darkgreen
    styles['Heading2'].spaceAfter = 8
    styles['Heading2'].spaceBefore = 12
    
    # Add custom style
    styles.add(ParagraphStyle(
        name='NormalIndent',
        parent=styles['Normal'],
        spaceBefore=6,
        spaceAfter=6,
        leftIndent=12,
    ))
    
    elements = []
    
    # Title
    if spec.get("title"):
        elements.append(Paragraph(f"<b>{spec['title']}</b>", styles['Title']))
        elements.append(Spacer(1, 0.2 * inch))
    
    if spec.get("author"):
        elements.append(Paragraph(f"by {spec['author']}", styles['Normal']))
        elements.append(Spacer(1, 0.3 * inch))
    
    # Elements
    for elem in spec.get("elements", []):
        elem_type = elem.get("type")
        
        if elem_type == "heading":
            style_name = f"Heading{elem.get('level', 1)}"
            elements.append(Paragraph(elem.get("text", ""), styles[style_name]))
        
        elif elem_type == "paragraph":
            text = elem.get("text", "")
            style = styles['NormalIndent'] if elem.get("indent") else styles['Normal']
            elements.append(Paragraph(text, style))
        
        elif elem_type == "pagebreak":
            elements.append(PageBreak())
        
        elif elem_type == "table":
            data = elem.get("data", [])
            if data:
                col_widths = elem.get("col_widths")
                if col_widths:
                    col_widths = [w * inch for w in col_widths]
                else:
                    n_cols = len(data[0])
                    col_widths = [(doc.width) / n_cols] * n_cols
                
                table = Table(data, colWidths=col_widths)
                table_style = TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 9),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
                    ('FONTSIZE', (0, 1), (-1, -1), 8),
                    ('TOPPADDING', (0, 1), (-1, -1), 4),
                    ('BOTTOMPADDING', (0, 1), (-1, -1), 4),
                ])
                table.setStyle(table_style)
                elements.append(table)
        
        elements.append(Spacer(1, 0.1 * inch))
    
    doc.build(elements)
    return {"success": True, "output": output_path}


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate PDF from JSON spec")
    parser.add_argument("spec_file", help="Path to JSON spec file")
    parser.add_argument("-o", "--output", default="output.pdf", help="Output PDF path")
    args = parser.parse_args()
    
    spec_path = Path(args.spec_file)
    if not spec_path.exists():
        print(json.dumps({"error": f"Spec file not found: {args.spec_file}"}))
        sys.exit(1)
    
    with open(spec_path) as f:
        spec = json.load(f)
    
    result = create_pdf(spec, args.output)
    print(json.dumps(result))
