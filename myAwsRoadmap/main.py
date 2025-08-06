from datetime import date
from fpdf import FPDF

# Create a PDF class
class RoadmapPDF(FPDF):
    def __init__(self):
        super().__init__()
        # Register the DejaVu Thin font
        self.add_font("DejaVu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", uni=True)
        self.set_auto_page_break(auto=True, margin=15)

    def header(self):
        self.set_font("DejaVu", "", 14)
        self.cell(0, 10, "Roadmap to Building Your Own Cloud Platform (AWS for Africa)", ln=True, align="C")
        self.ln(5)

    def chapter_title(self, title):
        self.set_font("DejaVu", "", 12)
        self.set_text_color(0, 0, 128)
        self.cell(0, 10, title, ln=True)
        self.ln(2)

    def chapter_body(self, body):
        self.set_font("DejaVu", "", 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 8, body)
        self.ln()

# Create instance of PDF
pdf = RoadmapPDF()
pdf.add_page()

# Title Page
pdf.set_font("DejaVu", "", 16)
pdf.cell(0, 10, "Cloud Platform Builder's Roadmap", ln=True, align="C")
pdf.ln(10)

pdf.set_font("DejaVu", "", 12)
pdf.cell(0, 10, f"Generated on {date.today().strftime('%B %d, %Y')}", ln=True, align="C")
pdf.ln(20)

# Add roadmap content
sections = [
    ("Phase 1: Learn & Launch with Proxmox (0–6 months)",
     "- Set up a single-node Proxmox server.\n"
     "- Offer basic VPS services to test the market.\n"
     "- Learn about virtualization (KVM), containers (LXC), and Linux sysadmin skills.\n"
     "- Get experience with backups, networking, and monitoring tools.\n"
     "- Start small monetization (local businesses, devs)."),

    ("Phase 2: Study & Experiment with OpenStack (6–12 months)",
     "- Install OpenStack using DevStack or MicroStack.\n"
     "- Learn OpenStack components: Nova, Neutron, Keystone, Glance, Horizon, Cinder, Swift.\n"
     "- Explore basic automation, APIs, and dashboard features.\n"
     "- Join OpenStack and cloud-native communities for support."),

    ("Phase 3: Deploy Multi-Node & Public Cloud (1–2 years)",
     "- Plan multi-node architecture with redundancy.\n"
     "- Use Ceph for scalable storage.\n"
     "- Integrate Kubernetes and infrastructure-as-code (e.g., Terraform, Ansible).\n"
     "- Set up user billing, metering, and monitoring (e.g., Prometheus, Grafana).\n"
     "- Launch public-facing services in African regions."),

    ("Phase 4: Build Developer Tools & Cloud Services (2+ years)",
     "- Offer object storage (S3-compatible), compute APIs, serverless functions, etc.\n"
     "- Build SDKs, CLI tools, and CI/CD integrations.\n"
     "- Attract developers with training, documentation, and low-cost access.\n"
     "- Partner with local ISPs, data centers, and government programs.\n"
     "- Scale across countries with regional availability zones.")
]

for title, content in sections:
    pdf.chapter_title(title)
    pdf.chapter_body(content)

# Save PDF
pdf.output("Cloud_Platform_Roadmap.pdf")
