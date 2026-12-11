import markdown
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import os

input_file = "all_markdowns.md"
output_file = "styled_notes.pdf"

try:
    # Read markdown file
    with open(input_file, "r", encoding="utf-8") as f:
        markdown_text = f.read()
    
    # Create PDF document
    doc = SimpleDocTemplate(output_file, pagesize=A4, topMargin=0.75*inch, bottomMargin=0.75*inch)
    
    # Define custom styles matching the CSS theme
    styles = getSampleStyleSheet()
    
    heading_color = "#3B82F6"
    text_color = "#F8FAFC"
    code_bg = "#111827"
    
    # Create custom styles
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor(heading_color),
        spaceAfter=12,
        borderPadding=5
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=colors.HexColor(heading_color),
        spaceAfter=10
    )
    
    heading3_style = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=colors.HexColor(heading_color),
        spaceAfter=8
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        textColor=colors.HexColor(text_color),
        fontSize=11,
        spaceAfter=6
    )
    
    code_style = ParagraphStyle(
        'CustomCode',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=9,
        textColor=colors.HexColor(text_color),
        leftIndent=20,
        spaceAfter=6
    )
    
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['Normal'],
        textColor=colors.HexColor(text_color),
        fontSize=10,
        leftIndent=20,
        bulletIndent=10,
        spaceAfter=6
    )
    
    # Build story with content
    story = []
    
    # Parse markdown and build story
    lines = markdown_text.split('\n')
    in_code_block = False
    code_block_content = ""
    
    for line in lines:
        # Check for code blocks
        if line.strip().startswith('```'):
            if in_code_block:
                # End of code block
                if code_block_content.strip():
                    # Don't use HTML tags, just add the content directly
                    safe_content = code_block_content.strip().replace('<', '&lt;').replace('>', '&gt;').replace('`', '')
                    story.append(Paragraph(safe_content, code_style))
                    story.append(Spacer(1, 0.1*inch))
                code_block_content = ""
                in_code_block = False
            else:
                # Start of code block
                in_code_block = True
                code_block_content = ""
            continue
        
        if in_code_block:
            code_block_content += line + '\n'
            continue
        
        # Regular line processing
        stripped_line = line.rstrip()
        
        if not stripped_line:
            story.append(Spacer(1, 0.05*inch))
        elif stripped_line.startswith('# '):
            # Heading 1
            text = stripped_line[2:].strip()
            safe_text = text.replace('<', '&lt;').replace('>', '&gt;').replace('`', '')
            story.append(Paragraph(safe_text, heading1_style))
        elif stripped_line.startswith('## '):
            # Heading 2
            text = stripped_line[3:].strip()
            safe_text = text.replace('<', '&lt;').replace('>', '&gt;').replace('`', '')
            story.append(Paragraph(safe_text, heading2_style))
        elif stripped_line.startswith('### '):
            # Heading 3
            text = stripped_line[4:].strip()
            safe_text = text.replace('<', '&lt;').replace('>', '&gt;').replace('`', '')
            story.append(Paragraph(safe_text, heading3_style))
        elif stripped_line.startswith('- ') or stripped_line.startswith('* '):
            # Bullet point
            text = stripped_line[2:].strip()
            # Escape any problematic characters
            safe_text = text.replace('<', '&lt;').replace('>', '&gt;').replace('`', '')
            story.append(Paragraph('• ' + safe_text, bullet_style))
        elif stripped_line.startswith('    ') or stripped_line.startswith('\t'):
            # Indented code or list item
            text = stripped_line.lstrip()
            # Escape any problematic characters
            safe_text = text.replace('<', '&lt;').replace('>', '&gt;').replace('`', '')
            story.append(Paragraph(safe_text, code_style))
        else:
            # Normal paragraph
            if stripped_line:
                # Escape any HTML-like content
                safe_line = stripped_line.replace('<', '&lt;').replace('>', '&gt;').replace('`', '')
                story.append(Paragraph(safe_line, normal_style))
    
    # Build PDF
    doc.build(story)
    print(f"✅ Styled PDF created: {output_file}")
    
except Exception as e:
    print(f"❌ Error creating PDF: {e}")
    import traceback
    traceback.print_exc()
