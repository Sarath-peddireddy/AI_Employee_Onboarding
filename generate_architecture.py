from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import inch

def draw_box(c, x, y, width, height, text, color):
    """Draw a colored box with text"""
    c.setFillColor(color)
    c.rect(x, y, width, height, fill=1, stroke=0)
    
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 11)
    
    # Center text
    text_width = c.stringWidth(text, "Helvetica-Bold", 11)
    text_x = x + (width - text_width) / 2
    text_y = y + height / 2 - 5
    
    c.drawString(text_x, text_y, text)

def draw_arrow(c, x1, y1, x2, y2):
    """Draw an arrow between two points"""
    c.setStrokeColor(colors.HexColor('#718096'))
    c.setLineWidth(2)
    c.line(x1, y1, x2, y2)
    
    # Arrowhead
    c.circle(x2, y2, 3, fill=1, stroke=0)

# Create PDF
c = canvas.Canvas("docs/architecture.pdf", pagesize=landscape(letter))
width, height = landscape(letter)

# Title
c.setFont("Helvetica-Bold", 20)
c.setFillColor(colors.HexColor('#1a202c'))
c.drawCentredString(width/2, height - 0.5*inch, "AI-Native Onboarding Platform - System Architecture")

c.setFont("Helvetica", 10)
c.setFillColor(colors.HexColor('#718096'))
c.drawCentredString(width/2, height - 0.75*inch, "High-Level Design showing components, data flow, and AI integration")

# Define colors
frontend_color = colors.HexColor('#667eea')
backend_color = colors.HexColor('#48bb78')
db_color = colors.HexColor('#ed8936')
ai_color = colors.HexColor('#9f7aea')
external_color = colors.HexColor('#3182ce')

# Layer 1: Frontend (Top)
y_pos = height - 1.5*inch
draw_box(c, 1*inch, y_pos, 2*inch, 0.6*inch, "React Frontend", frontend_color)
draw_box(c, 3.5*inch, y_pos, 1.8*inch, 0.6*inch, "Employee UI", frontend_color)
draw_box(c, 5.8*inch, y_pos, 1.8*inch, 0.6*inch, "HR Dashboard", frontend_color)
draw_box(c, 8.1*inch, y_pos, 1.8*inch, 0.6*inch, "Manager View", frontend_color)

# Arrows from frontend to backend
backend_y = y_pos - 1.2*inch
draw_arrow(c, 2*inch, y_pos, 2*inch, backend_y + 0.6*inch)
draw_arrow(c, 4.4*inch, y_pos, 4.4*inch, backend_y + 0.6*inch)
draw_arrow(c, 6.7*inch, y_pos, 6.7*inch, backend_y + 0.6*inch)

# Layer 2: Backend API
draw_box(c, 0.5*inch, backend_y, 9.5*inch, 0.6*inch, "FastAPI Backend - RESTful APIs (Authentication, Task Management, Document Upload, Chat, Analytics)", backend_color)

# Arrows from backend to services
services_y = backend_y - 1.2*inch
draw_arrow(c, 2*inch, backend_y, 2*inch, services_y + 0.6*inch)
draw_arrow(c, 4*inch, backend_y, 4*inch, services_y + 0.6*inch)
draw_arrow(c, 6*inch, backend_y, 6*inch, services_y + 0.6*inch)
draw_arrow(c, 8*inch, backend_y, 8*inch, services_y + 0.6*inch)

# Layer 3: Services & AI
draw_box(c, 0.5*inch, services_y, 1.8*inch, 0.6*inch, "Task Engine", backend_color)
draw_box(c, 2.8*inch, services_y, 1.8*inch, 0.6*inch, "Document OCR", backend_color)
draw_box(c, 5.1*inch, services_y, 2.2*inch, 0.6*inch, "AI Chatbot", ai_color)
draw_box(c, 7.8*inch, services_y, 2.2*inch, 0.6*inch, "Analytics Engine", backend_color)

# Layer 4: Data & AI Layer
db_y = services_y - 1.2*inch
draw_arrow(c, 1.4*inch, services_y, 1.4*inch, db_y + 0.6*inch)
draw_arrow(c, 3.7*inch, services_y, 3.7*inch, db_y + 0.6*inch)
draw_arrow(c, 6.2*inch, services_y, 6.2*inch, db_y + 0.6*inch)
draw_arrow(c, 8.9*inch, services_y, 8.9*inch, db_y + 0.6*inch)

draw_box(c, 0.5*inch, db_y, 2.3*inch, 0.6*inch, "SQLite/PostgreSQL", db_color)
draw_box(c, 3.3*inch, db_y, 2.3*inch, 0.6*inch, "Pytesseract OCR", ai_color)
draw_box(c, 6.1*inch, db_y, 2.3*inch, 0.6*inch, "DeepSeek LLM", ai_color)
draw_box(c, 8.9*inch, db_y, 1.1*inch, 0.6*inch, "Cache", db_color)

# Layer 5: External Integrations (Bottom)
ext_y = db_y - 1.2*inch
draw_arrow(c, 1.6*inch, db_y, 1.6*inch, ext_y + 0.6*inch)
draw_arrow(c, 5*inch, db_y, 5*inch, ext_y + 0.6*inch)
draw_arrow(c, 8.5*inch, db_y, 8.5*inch, ext_y + 0.6*inch)

draw_box(c, 0.5*inch, ext_y, 1.8*inch, 0.6*inch, "SSO (Okta)", external_color)
draw_box(c, 2.8*inch, ext_y, 1.8*inch, 0.6*inch, "HRIS APIs", external_color)
draw_box(c, 5.1*inch, ext_y, 1.8*inch, 0.6*inch, "Email/SMTP", external_color)
draw_box(c, 7.4*inch, ext_y, 2.6*inch, 0.6*inch, "File Storage (S3)", external_color)

# Data Flow Annotations
c.setFont("Helvetica-Bold", 9)
c.setFillColor(colors.HexColor('#2d3748'))

annot_y = ext_y - 0.8*inch
c.drawString(0.5*inch, annot_y, "Key Data Flows:")
c.setFont("Helvetica", 8)
c.setFillColor(colors.HexColor('#4a5568'))
c.drawString(0.5*inch, annot_y - 0.2*inch, "1. Employee uploads document → OCR extracts data → Validates → Stores in DB")
c.drawString(0.5*inch, annot_y - 0.4*inch, "2. AI generates tasks → Task Engine assigns → Employee views & completes")
c.drawString(0.5*inch, annot_y - 0.6*inch, "3. Employee asks question → AI Chatbot → DeepSeek LLM → Returns contextual answer")
c.drawString(0.5*inch, annot_y - 0.8*inch, "4. HR views dashboard → Analytics Engine queries DB → Real-time metrics displayed")

# Legend
legend_y = annot_y - 1.4*inch
c.setFont("Helvetica-Bold", 9)
c.setFillColor(colors.HexColor('#2d3748'))
c.drawString(6.5*inch, legend_y, "Legend:")

c.setFillColor(frontend_color)
c.rect(6.5*inch, legend_y - 0.25*inch, 0.3*inch, 0.15*inch, fill=1)
c.setFillColor(colors.HexColor('#4a5568'))
c.setFont("Helvetica", 8)
c.drawString(6.9*inch, legend_y - 0.23*inch, "Frontend Layer")

c.setFillColor(backend_color)
c.rect(6.5*inch, legend_y - 0.45*inch, 0.3*inch, 0.15*inch, fill=1)
c.setFillColor(colors.HexColor('#4a5568'))
c.drawString(6.9*inch, legend_y - 0.43*inch, "Backend Services")

c.setFillColor(ai_color)
c.rect(6.5*inch, legend_y - 0.65*inch, 0.3*inch, 0.15*inch, fill=1)
c.setFillColor(colors.HexColor('#4a5568'))
c.drawString(6.9*inch, legend_y - 0.63*inch, "AI Components")

c.setFillColor(db_color)
c.rect(6.5*inch, legend_y - 0.85*inch, 0.3*inch, 0.15*inch, fill=1)
c.setFillColor(colors.HexColor('#4a5568'))
c.drawString(6.9*inch, legend_y - 0.83*inch, "Data Layer")

c.setFillColor(external_color)
c.rect(6.5*inch, legend_y - 1.05*inch, 0.3*inch, 0.15*inch, fill=1)
c.setFillColor(colors.HexColor('#4a5568'))
c.drawString(6.9*inch, legend_y - 1.03*inch, "External Integrations")

# Footer
c.setFont("Helvetica-Oblique", 8)
c.setFillColor(colors.HexColor('#a0aec0'))
c.drawCentredString(width/2, 0.3*inch, "Multi-tenant architecture with role-based access control, audit logging, and horizontal scalability")

c.save()
print("✅ Architecture diagram generated: docs/architecture.pdf")
