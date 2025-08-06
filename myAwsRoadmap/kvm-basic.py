from fpdf import FPDF

# Create a PDF for KVM Essentials Cheat Sheet
class KVMCheatSheetPDF(FPDF):
    
    def __init__(self):
        super().__init__()
        # Register the DejaVu Thin font
        self.add_font("DejaVu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", uni=True)
        self.set_auto_page_break(auto=True, margin=15)
    
    def header(self):
        self.set_font("DejaVu", "", 14)
        self.cell(0, 10, "KVM Virtualization Basics Cheat Sheet", ln=True, align="C")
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
pdf = KVMCheatSheetPDF()
pdf.add_page()

# Title Page
pdf.set_font("DejaVu", "", 16)
pdf.cell(0, 10, "KVM Virtualization Basics Cheat Sheet", ln=True, align="C")
pdf.ln(10)

# KVM Essentials
sections = [
    ("1. What is KVM and How It Works",
     "KVM (Kernel-based Virtual Machine) is a Linux kernel module that allows the host machine to run virtual machines (VMs) using the host's CPU.\n"
     "QEMU provides hardware emulation and management of virtual machines.\n"
     "Difference between KVM (kernel-level) and QEMU (emulation)."),

    ("2. Creating and Managing VMs",
     "- Use tools like `virt-install` or `virsh` to create VMs.\n"
     "- Understand VM images (`.qcow2`, `.raw`, `.iso`).\n"
     "- Manage resources (CPU, RAM, Storage) and attach storage or network interfaces."),

    ("3. Storage for VMs",
     "- Types of storage: Local (LVM, ZFS) and shared/network (NFS, Ceph).\n"
     "- Difference between thin provisioning and full allocation."),

    ("4. Networking in KVM",
     "- Bridged networking: VMs share the network with the host.\n"
     "- NAT (VMs get IPs behind a NAT gateway).\n"
     "- Use isolated networks for private connections."),

    ("5. VM Performance and Optimization",
     "- Tune VM resources: CPU, RAM, disk allocation.\n"
     "- Use VirtIO drivers for better performance.\n"
     "- Learn about ballooning, CPU pinning, and I/O tuning."),

    ("6. Security Basics",
     "- Use firewall tools like `iptables` for VM isolation.\n"
     "- Implement AppArmor or SELinux for security on Proxmox/Ubuntu.\n"
     "- Proper SSH and network security for VMs."),

    ("7. Backups and Snapshots",
     "- Take snapshots of VMs to save states.\n"
     "- Use automated backup systems for data protection.\n"
     "- Full vs incremental backups."),

    ("8. Common Tools",
     "- `virsh`: Command-line tool to manage VMs.\n"
     "- `virt-manager`: GUI for VM management.\n"
     "- `qemu-img`: Tool to manage disk images."),

    ("9. File and Image Formats",
     "- `.qcow2`: Flexible, supports snapshots and compression.\n"
     "- `.raw`: Simple format without compression or snapshots.\n"
     "- `.iso`: Bootable CD/DVD image for OS installation.")
]

for title, content in sections:
    pdf.chapter_title(title)
    pdf.chapter_body(content)

# Output the PDF
pdf.output("KVM_Virtualization_Basics_Cheat_Sheet.pdf")
