from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# Create PDF
pdf = SimpleDocTemplate(
    "docs/proposal.pdf",
    pagesize=letter,
    rightMargin=0.75*inch,
    leftMargin=0.75*inch,
    topMargin=0.75*inch,
    bottomMargin=0.75*inch
)

# Styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=20,
    textColor=colors.HexColor('#1a202c'),
    spaceAfter=6,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

subtitle_style = ParagraphStyle(
    'CustomSubtitle',
    parent=styles['Normal'],
    fontSize=11,
    textColor=colors.HexColor('#718096'),
    spaceAfter=20,
    alignment=TA_CENTER
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#2d3748'),
    spaceAfter=8,
    spaceBefore=12,
    fontName='Helvetica-Bold'
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['Normal'],
    fontSize=10,
    textColor=colors.HexColor('#4a5568'),
    spaceAfter=8,
    leading=14
)

bullet_style = ParagraphStyle(
    'CustomBullet',
    parent=styles['Normal'],
    fontSize=9,
    textColor=colors.HexColor('#4a5568'),
    leftIndent=20,
    spaceAfter=4,
    leading=12
)

# Content
story = []

# Title
story.append(Paragraph("AI-Native Employee Onboarding Platform", title_style))
story.append(Paragraph("Product Proposal - AuthBridge Assessment", subtitle_style))
story.append(Spacer(1, 0.2*inch))

# Product Vision
story.append(Paragraph("1. Product Vision", heading_style))
story.append(Paragraph(
    "Transform employee onboarding from a manual, fragmented process into an intelligent, automated experience powered by AI. "
    "This platform eliminates administrative overhead, ensures compliance, and creates a seamless Day 1 experience for new hires "
    "while giving HR teams real-time visibility and control.",
    body_style
))

# Client Problem
story.append(Paragraph("2. Client Problem Being Solved", heading_style))
story.append(Paragraph("• Inconsistent onboarding experiences across departments and locations", bullet_style))
story.append(Paragraph("• Manual document collection and verification creating compliance risks", bullet_style))
story.append(Paragraph("• New employees lost without clear guidance on tasks, policies, and procedures", bullet_style))
story.append(Paragraph("• HR teams spending 60-70% of time on administrative tasks vs strategic work", bullet_style))
story.append(Paragraph("• No real-time visibility into onboarding progress or bottlenecks", bullet_style))
story.append(Paragraph("• Poor new hire experience leading to early attrition (15-20% in first 90 days)", bullet_style))

# Target Users/Personas
story.append(Paragraph("3. Target Users & Personas", heading_style))
story.append(Paragraph("• <b>New Employees:</b> Need clear guidance, self-service capability, instant answers", bullet_style))
story.append(Paragraph("• <b>Hiring Managers:</b> Want visibility into direct reports' onboarding status", bullet_style))
story.append(Paragraph("• <b>HR Operations:</b> Require compliance tracking, document management, analytics", bullet_style))
story.append(Paragraph("• <b>IT/Admin Teams:</b> Need integration with HRIS, access provisioning systems", bullet_style))

# Business Assumptions
story.append(Paragraph("4. Business Assumptions", heading_style))
story.append(Paragraph("• B2B SaaS model - multi-tenant architecture supporting 100-10,000+ employees", bullet_style))
story.append(Paragraph("• Target: Mid-market to enterprise companies with 200+ employees", bullet_style))
story.append(Paragraph("• Pricing: Per-employee-per-month ($5-15 depending on tier and volume)", bullet_style))
story.append(Paragraph("• Integration required with existing HRIS (Workday, BambooHR, etc.)", bullet_style))
story.append(Paragraph("• Average 30-50 new hires per client per quarter", bullet_style))

# AI-Native Capabilities
story.append(Paragraph("5. AI-Native Capabilities", heading_style))
story.append(Paragraph("• <b>Smart Task Generation:</b> AI creates personalized onboarding checklists based on role, department, location", bullet_style))
story.append(Paragraph("• <b>Document Intelligence:</b> OCR extracts and validates data from uploaded documents (Aadhaar, PAN, certificates)", bullet_style))
story.append(Paragraph("• <b>Conversational Assistant:</b> 24/7 AI chatbot answers policy questions, guides employees, escalates complex issues", bullet_style))
story.append(Paragraph("• <b>Predictive Analytics:</b> AI identifies at-risk onboarding journeys and suggests interventions", bullet_style))
story.append(Paragraph("• <b>Intelligent Routing:</b> Auto-assigns tasks to right stakeholders based on context", bullet_style))

# Page Break
story.append(PageBreak())

# Page 2 Header
story.append(Paragraph("AI-Native Employee Onboarding Platform (Continued)", title_style))
story.append(Spacer(1, 0.2*inch))

# High-Level Architecture
story.append(Paragraph("6. High-Level Architecture", heading_style))
story.append(Paragraph("• <b>Frontend:</b> React SPA with responsive design, real-time updates", bullet_style))
story.append(Paragraph("• <b>Backend:</b> FastAPI (Python) with RESTful APIs, async task processing", bullet_style))
story.append(Paragraph("• <b>Database:</b> PostgreSQL (production) / SQLite (prototype) with multi-tenant isolation", bullet_style))
story.append(Paragraph("• <b>AI Layer:</b> DeepSeek LLM for conversational AI and task generation", bullet_style))
story.append(Paragraph("• <b>Document Processing:</b> Pytesseract OCR, PyPDF2 for text extraction and validation", bullet_style))
story.append(Paragraph("• <b>Integrations:</b> HRIS (Workday, BambooHR), SSO (Okta, Azure AD), Email (SMTP)", bullet_style))

# Scalability & Enterprise Considerations
story.append(Paragraph("7. Scalability & Enterprise Considerations", heading_style))
story.append(Paragraph("• <b>Multi-tenancy:</b> Data isolation per client, tenant-specific configurations", bullet_style))
story.append(Paragraph("• <b>Role-Based Access Control:</b> Granular permissions (Employee, Manager, HR Admin, Super Admin)", bullet_style))
story.append(Paragraph("• <b>Audit Logging:</b> Complete trail of all actions for compliance", bullet_style))
story.append(Paragraph("• <b>API Rate Limiting:</b> Prevent abuse, ensure fair resource allocation", bullet_style))
story.append(Paragraph("• <b>Horizontal Scaling:</b> Containerized deployment (Docker/Kubernetes) for load balancing", bullet_style))
story.append(Paragraph("• <b>Caching Strategy:</b> Redis for session management and frequently accessed data", bullet_style))

# Security & Compliance
story.append(Paragraph("8. Security & Compliance Assumptions", heading_style))
story.append(Paragraph("• <b>Data Encryption:</b> TLS 1.3 in transit, AES-256 at rest", bullet_style))
story.append(Paragraph("• <b>Authentication:</b> SSO integration (SAML 2.0, OAuth 2.0), MFA support", bullet_style))
story.append(Paragraph("• <b>Compliance:</b> GDPR, SOC 2 Type II, ISO 27001 readiness", bullet_style))
story.append(Paragraph("• <b>Data Residency:</b> Region-specific deployment options (US, EU, APAC)", bullet_style))
story.append(Paragraph("• <b>Document Security:</b> Encrypted storage, access logs, auto-expiry of sensitive docs", bullet_style))

# Modules Not Built
story.append(Paragraph("9. Modules Intentionally Not Built (Prototype Scope)", heading_style))
story.append(Paragraph("• <b>Advanced Approval Workflows:</b> Multi-level approval chains (focus on core journey first)", bullet_style))
story.append(Paragraph("• <b>Deep HRIS Integration:</b> Stubbed APIs instead of live connectors", bullet_style))
story.append(Paragraph("• <b>Mobile App:</b> Responsive web is sufficient for MVP", bullet_style))
story.append(Paragraph("• <b>Email Notifications:</b> In-app notifications only (avoid SMTP setup complexity)", bullet_style))
story.append(Paragraph("• <b>Advanced Analytics:</b> Basic dashboards only, no BI tool integration", bullet_style))
story.append(Paragraph("• <b>Customizable Workflows:</b> Drag-drop workflow builder deferred to v2", bullet_style))

# Trade-offs Made
story.append(Paragraph("10. Trade-offs Made During Implementation", heading_style))
story.append(Paragraph("• <b>SQLite vs PostgreSQL:</b> SQLite for simplicity in prototype; PostgreSQL for production", bullet_style))
story.append(Paragraph("• <b>Plain Password Storage:</b> Acceptable for demo; bcrypt/argon2 required for production", bullet_style))
story.append(Paragraph("• <b>Hardcoded API Keys:</b> Environment variables deferred to maintain setup simplicity", bullet_style))
story.append(Paragraph("• <b>Basic OCR:</b> Free Tesseract instead of cloud OCR to avoid external dependencies", bullet_style))
story.append(Paragraph("• <b>No Background Jobs:</b> Synchronous processing for MVP; Celery/RQ for production scale", bullet_style))
story.append(Paragraph("• <b>Limited Error Handling:</b> Happy-path focused; production needs comprehensive retry logic", bullet_style))

# Future Roadmap
story.append(Paragraph("11. Future Roadmap (Post-MVP)", heading_style))
story.append(Paragraph("• Mobile app (iOS/Android) for on-the-go access", bullet_style))
story.append(Paragraph("• Advanced workflow builder with drag-drop UI", bullet_style))
story.append(Paragraph("• Integration marketplace (Slack, Teams, Jira, etc.)", bullet_style))
story.append(Paragraph("• AI-powered onboarding insights and recommendations", bullet_style))
story.append(Paragraph("• Video onboarding modules with AI-generated summaries", bullet_style))
story.append(Paragraph("• Peer buddy matching using ML algorithms", bullet_style))

# Footer
story.append(Spacer(1, 0.3*inch))
story.append(Paragraph(
    "<i>This prototype demonstrates core AI-native onboarding capabilities in a working, demoable format. "
    "Built for AuthBridge assessment to showcase product thinking, engineering execution, and AI integration.</i>",
    ParagraphStyle('Footer', parent=body_style, fontSize=8, textColor=colors.HexColor('#a0aec0'), alignment=TA_CENTER)
))

# Build PDF
pdf.build(story)
print("✅ Two-pager proposal generated: docs/proposal.pdf")
