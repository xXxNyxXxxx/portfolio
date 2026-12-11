"""All portfolio content lives here. Edit this file; never the HTML."""

PROFILE = {
    "name": "Camille C. Contemprato",
    "title": "Python Web Developer & Application Support Specialist",
    "availability": "Available for Python & App Support Roles · Biñan, PH",
    "tagline": (
        "Building full-stack Python web applications and keeping enterprise "
        "systems, databases, and workflows running reliably."
    ),
    "location": "Biñan City, Laguna, Philippines",
    "stack": ["Python", "Flask", "SQL", "JavaScript"],
    "hero_pills": [
        {"icon": "briefcase", "label": "3+ Years Enterprise IT & HRIS"},
        {"icon": "code", "label": "Python · Flask · SQL · JS"},
        {"icon": "award", "label": "ITIL® Foundation Certified"},
    ],
    "bio": [
        "I'm a Python web developer and application support specialist with "
        "3+ years of experience building full-stack web applications and "
        "supporting live enterprise systems. I specialize in Python, Flask, "
        "and SQL—developing clean, modular web apps alongside data validation, "
        "system configuration, and production troubleshooting.",
        "I enjoy finding the root cause of complex issues, automating repetitive "
        "workflows, and writing clear documentation so teams can move faster. "
        "I hold an ITIL Foundation certification and a BS in Information "
        "Technology from Cavite State University.",
    ],
    "contact_blurb": (
        "I'm open to Python web development, application support, and technical "
        "operations roles. The fastest way to reach me is email."
    ),
    "hosting_note": (
        "Live demos run on Render's free tier if an app hasn't been visited "
        "recently, the first load may take 30-50 seconds while the server wakes up."
    ),
    "github": "https://github.com/xXxNyxXxxx",
    "linkedin": "https://linkedin.com/in/camille-contemprato",
    "email": "millecontemprato02@gmail.com",
}

SKILLS = {
    "Python & web development": [
        "Python & Flask",
        "Jinja2 & Bootstrap 5",
        "HTML5, CSS3 & JavaScript",
        "SQLAlchemy & REST APIs",
        "Git & GitHub workflows",
    ],
    "Databases & business systems": [
        "SQL (CRUD, joins, data validation)",
        "SQLite & PostgreSQL",
        "Data migration & integrity checks",
        "HRIS: Payroll, Employee Records, Attendance",
        "Pandas & Plotly data analysis",
    ],
    "Application & production support": [
        "Root-cause analysis & debugging",
        "Live production support",
        "Pre & post-deployment testing",
        "Requirements gathering",
        "Technical guides & user training",
    ],
    "Enterprise platforms & security": [
        "Microsoft Intune (MDM) & Microsoft 365",
        "ManageEngine & PowerShell scripts",
        "Trellix & Duo security",
        "Ivanti ticketing & SLA compliance",
        "IT asset management (ITAMS)",
    ],
}

PROJECTS = [
    {
        "id": "taskflow",
        "category": "web",
        "status": "Live Sandbox",
        "images": [
            {
                "src": "images/projects/taskflow/taskflow-signin.png",
                "caption": "TaskFlow Sign-in & Role-based Access Control (RBAC) Landing Page",
            },
            {
                "src": "images/projects/taskflow/taskflow-superadmin-overview.png",
                "caption": "Super Admin - multi-tenant workspace overview & high-level KPIs",
            },
            {
                "src": "images/projects/taskflow/taskflow-superadmin-kanban-projects.png",
                "caption": "Super Admin - organization-wide Kanban board across active projects",
            },
            {
                "src": "images/projects/taskflow/taskflow-superadmin-analytics.png",
                "caption": "Super Admin - interactive workload & completion analytics charts",
            },
            {
                "src": "images/projects/taskflow/taskflow-superadmin-calendar.png",
                "caption": "Super Admin - master milestone & deadline calendar view",
            },
            {
                "src": "images/projects/taskflow/taskflow-superadmin-teamgovernance.png",
                "caption": "Super Admin - role-based team governance & user permission controls",
            },
            {
                "src": "images/projects/taskflow/taskflow-superadmin-workspace-projects.png",
                "caption": "Super Admin - workspace project directory & assignment management",
            },
            {
                "src": "images/projects/taskflow/taskflow-superadmin-workspace-settings.png",
                "caption": "Super Admin - tenant workspace configuration & deadline policy settings",
            },
            {
                "src": "images/projects/taskflow/taskflow-lead-overview.png",
                "caption": "Project Lead - team progress overview & pending deadline extension requests",
            },
            {
                "src": "images/projects/taskflow/taskflow-lead-kanban-project.png",
                "caption": "Project Lead - project Kanban board with subtask delegation controls",
            },
            {
                "src": "images/projects/taskflow/taskflow-member-kanbanview.png",
                "caption": "Member - focused personal Kanban task board & status updates",
            },
        ],
        "title": "TaskFlow Multi-Tenant Kanban SaaS",
        "summary": "Role-based project management web app with Super Admin analytics, team governance, subtask delegation, and deadline controls.",
        "description": (
            "A multi-tenant Kanban and project management SaaS web application built "
            "with Python and Flask, architected around strict role-based permissions "
            "for Super Admins, Project Leads, and Team Members."
        ),
        "highlights": [
            "Engineered a three-tier role-based access control (RBAC) system separating Super Admin, Project Lead, and Member views and permissions",
            "Built a Super Admin command center featuring workspace-wide analytics charts, master calendar tracking, team governance, and tenant settings",
            "Implemented Project Lead workflows for subtask delegation, project overview monitoring, and configurable deadline extension caps",
            "Designed a streamlined Member Kanban board focused on daily task execution, status transitions, and deadline visibility",
            "Structured with modular Flask Blueprints, SQLAlchemy models, service layers, and environment-based configuration",
        ],
        "tech": ["Python", "Flask", "SQLAlchemy", "JavaScript", "Bootstrap 5"],
        "github": None,
        "live": "https://taskflow-sandbox.onrender.com/",
        "featured": True,
    },
    {
        "id": "pdf-to-audiobook",
        "category": "web",
        "status": "Live Demo",
        "images": [
            {
                "src": "images/projects/pdf-to-audiobook-converter/audio-converter.png",
                "caption": "PDF-to-Audiobook Converter"
            }
        ],
        "title": "PDF-to-Audiobook Converter",
        "summary": "Full-stack Flask web app that extracts text from PDFs and generates spoken audio via the ElevenLabs API.",
        "description": (
            "A web application that converts uploaded PDF documents into playable "
            "and downloadable audio files using a clean, swappable text-to-speech "
            "service architecture."
        ),
        "highlights": [
            "Integrated the ElevenLabs Text-to-Speech API behind a swappable provider design pattern",
            "Built server-side PDF text extraction, validation, and audio file handling in Flask",
            "Deployed on Render via GitHub with secure environment variable management",
        ],
        "tech": ["Python", "Flask", "ElevenLabs API", "REST API", "HTML/CSS"],
        "github": "https://github.com/xXxNyxXxxx/pdf-to-audiobook",
        "live": "https://pdf-to-audiobook-7spw.onrender.com/",
        "featured": True,
    },
    {
        "id": "typeflow",
        "category": "web",
        "status": "Live Demo",
        "images": [
            {
                "src": "images/projects/typeflow/typeflow-speedtest.png",
                "caption": "TypeFlow Typing Speed Test"
            }
        ],
        "title": "TypeFlow Typing Speed Test",
        "summary": "API-driven Flask typing speed test with multi-duration timers, difficulty tiers, and personal best tracking.",
        "description": (
            "An interactive typing speed benchmark application powered by a Flask "
            "backend API and responsive client-side WPM and accuracy tracking."
        ),
        "highlights": [
            "Created 15s, 30s, and 60s timed test modes across Easy, Medium, and Hard difficulty levels",
            "Implemented real-time WPM, accuracy calculation, and collapsible typing hints",
            "Added persistent localStorage personal best scoreboards per difficulty mode",
        ],
        "tech": ["Python", "Flask", "REST API", "JavaScript", "CSS3"],
        "github": "https://github.com/xXxNyxXxxx/typing-speed-test",
        "live": "https://typing-speed-test-79m3.onrender.com/",
        "featured": True,
    },

    {
        "id": "cafe-mija",
        "category": "web",
        "status": "In Development · Private Client Build",
        "images": [
            {
                "src": "images/projects/cafe-mija/cafe-mija-customer-menu.png",
                "caption": "Customer storefront & categorized digital menu browsing",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-customer-addtobag-customize-order.png",
                "caption": "Item customization modal & interactive shopping bag drawer",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-customer-checkout.png",
                "caption": "Checkout flow with 1 km delivery radius check & E-Wallet/COD options",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-customer-orders-and-history.png",
                "caption": "Customer order tracking & past purchase history view",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-customer-eventbooking.png",
                "caption": "Private cafe event & catering booking inquiry form",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-admin-store-front.png",
                "caption": "Owner admin portal — storefront status & operational overview",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-admin-live-order.png",
                "caption": "Admin live order queue with real-time status updates",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-admin-menu.png",
                "caption": "Admin menu & inventory management (add, edit, toggle availability)",
            },
            {
                "src": "images/projects/cafe-mija/cafe-mija-admin-event-inq.png",
                "caption": "Admin event booking inquiry review & scheduling dashboard",
            },
        ],
        "title": "Cafe Mija Ordering & Event Booking Platform",
        "summary": "Custom online ordering and event inquiry web app with 1 km delivery radius checks, order tracking, and an owner admin dashboard.",
        "description": (
            "A full-stack Flask web application built for a local cafe owner to "
            "digitize menu browsing, enforce neighborhood delivery rules, track "
            "live customer orders, and manage private event booking inquiries."
        ),
        "highlights": [
            "Built a customer-facing digital menu with item customization, interactive shopping bag, and live order history tracking",
            "Enforced a custom 1 km delivery radius check and 250 PHP minimum order threshold prior to checkout",
            "Implemented flexible checkout workflows supporting both E-Wallet and Cash-on-Delivery (COD) payments",
            "Created a dedicated private event booking inquiry system for cafe reservations and group packages",
            "Developed a role-protected owner admin dashboard to manage storefront status, live order queues, menu availability, and event inquiries",
        ],
        "tech": ["Python", "Flask", "SQLite", "JavaScript", "Bootstrap 5"],
        "github": None,
        "live": None,
        "featured": True,
    },
    {
        "id": "portfolio-website",
        "category": "web",
        "status": "Live Site",
        "images": [
            {
                "src": "images/projects/portfolio.png",
                "caption": "This Portfolio Website"
            }
        ],
        "title": "This Portfolio Website",
        "summary": "Data-driven Flask portfolio where all content, skills, and case studies render from one Python module.",
        "description": (
            "A responsive, dual-theme portfolio built with Flask and Jinja2. "
            "All profile details, skills, and project case studies live in a single "
            "Python data module, keeping updates clean and modular."
        ),
        "highlights": [
            "Dynamic project detail pages via slug-based routing (/project/<id>)",
            "Interactive category filtering, multi-photo carousel support, and dark/light theme persistence",
            "Version-controlled on GitHub and deployed on Render with environment-based secrets",
        ],
        "tech": ["Python", "Flask", "Jinja2", "Bootstrap 5", "CSS3"],
        "github": "https://github.com/xXxNyxXxxx/portfolio",
        "live": "https://camille-portfolio.onrender.com/",
        "featured": True,
    },
    {
        "id": "chroma-extract",
        "category": "web",
        "status": "Live on Render · Open Source",
        "images": [
            {
                "src": "images/projects/color-extractor/chroma-extract-dark-hero.png",
                "caption": "Dark-mode workspace image upload, proportional distribution bar & extracted swatch cards",
            },
            {
                "src": "images/projects/color-extractor/chroma-extract-wcag-checker.png",
                "caption": "Real-time WCAG 2.1 contrast checker with quick-assign FG/BG swatch controls",
            },
            {
                "src": "images/projects/color-extractor/chroma-extract-light-mode.png",
                "caption": "Adaptive light theme & custom color picker overrides for testing UI surfaces",
            },
            {
                "src": "images/projects/color-extractor/chroma-extract-png-card.png",
                "caption": "Client-side HTML5 Canvas export generating a shareable PNG palette reference card",
            },
        ],
        "title": "ChromaExtract Image Color Palette & Accessibility Studio",
        "summary": "Full-stack NumPy & Pillow color extraction studio with Median Cut clustering, real-time WCAG 2.1 contrast auditing, and multi-format exports.",
        "description": (
            "A full-stack Python and Flask web application that extracts dominant "
            "color palettes from uploaded images in memory, verifies text legibility "
            "against WCAG 2.1 AA/AAA standards, and exports ready-to-use CSS variables, "
            "JSON specs, and shareable PNG palette cards."
        ),
        "highlights": [
            "Built an in-memory NumPy and Pillow extraction pipeline using Median Cut quantization and alpha-channel masking so transparent cutouts never skew palettes toward black",
            "Implemented dual extraction modes supporting both visually distinct color clusters and exact raw pixel-frequency counting",
            "Engineered a live WCAG 2.1 contrast checker with automatic highest-contrast pairing, swatch quick-assign buttons (Set FG / Set BG), and custom color picker overrides",
            "Added one-click HEX, RGB, and HSL clipboard copying alongside client-side exports for CSS custom properties, JSON specs, and HTML5 Canvas PNG cards",
            "Hardened the application with Flask-WTF CSRF protection, strict MIME/header validation, a JSON REST API (/api/extract), and a 12-test pytest suite",
        ],
        "tech": ["Python", "Flask", "NumPy", "Pillow", "JavaScript", "HTML5 Canvas"],
        "github": "https://github.com/xXxNyxXxxx/color-exrtractor",
        "live": "https://color-exrtractor.onrender.com/",
        "featured": True,
    },
    {
        "id": "hris-implementation",
        "category": "enterprise",
        "status": "Enterprise Case Study",
        "images": [],
        "title": "HRIS System Implementation",
        "summary": "Payroll, employee records, and attendance modules configured to enterprise client requirements.",
        "description": (
            "Supported web-based HRIS applications from business planning through "
            "live production deployment, configuring modules around each client's "
            "operational workflows."
        ),
        "highlights": [
            "Implemented Payroll, Employee Records, and Attendance modules for enterprise clients",
            "Gathered business requirements and translated them into system configurations",
            "Executed pre- and post-deployment test cases to verify production stability",
            "Delivered user training, process flows, and client-facing demonstrations",
        ],
        "tech": ["HRIS", "SQL", "Web Applications", "Documentation"],
        "github": None,
        "live": None,
        "featured": True,
    },
    {
        "id": "sql-data-migration",
        "category": "enterprise",
        "status": "Enterprise Case Study",
        "images": [],
        "title": "SQL Data Migration & Validation",
        "summary": "Migrating, validating, and reconciling records across live HR and payroll databases.",
        "description": (
            "Executed data corrections, reconciliation, and migration workflows "
            "across live HR and payroll systems to keep production records accurate."
        ),
        "highlights": [
            "Wrote SQL queries (CRUD operations and multi-table joins) for data updates and fixes",
            "Analyzed and resolved discrepancies between HR and payroll datasets",
            "Validated migrated records post-execution to protect data integrity",
        ],
        "tech": ["SQL", "Data Validation", "Data Migration"],
        "github": None,
        "live": None,
        "featured": True,
    },
    {
        "id": "enterprise-device-support",
        "category": "enterprise",
        "status": "Enterprise Case Study",
        "images": [],
        "title": "Enterprise Device & Production Support",
        "summary": "Endpoint security with Intune, PowerShell automation, and multi-client SLA ticket resolution.",
        "description": (
            "Managed corporate device compliance, remote software deployments, "
            "and Level 1/2 incident escalations across enterprise environments."
        ),
        "highlights": [
            "Enforced device compliance and security policies with Microsoft Intune, Trellix, and Duo",
            "Ran PowerShell scripts for Microsoft 365 and Intune provisioning tasks",
            "Deployed software remotely via ManageEngine and tracked assets in ITAMS",
            "Resolved high-volume Ivanti tickets within strict SLA targets and authored KB guides",
        ],
        "tech": ["Microsoft Intune", "PowerShell", "Microsoft 365", "Ivanti", "SLA"],
        "github": None,
        "live": None,
        "featured": True,
    },
]

EXPERIENCE = [
    {
        "role": "Service Desk Analyst",
        "company": "Trends Group Inc.",
        "period": "October 2024 to April 2026",
        "points": [
            "Handled high-volume Level 1 and 2 tickets in Ivanti across chat, email, and calls, meeting strict SLA targets",
            "Managed devices with Microsoft Intune and administered Trellix and Duo for endpoint security and sign-in",
            "Deployed software remotely with ManageEngine and ran PowerShell scripts for Microsoft 365 and Intune tasks",
            "Tracked IT assets in ITAMS and submitted regular service and asset reports",
            "Carried out preventive maintenance and component-level hardware checks on laptops and desktops",
        ],
    },
    {
        "role": "Junior Application Specialist",
        "company": "ACLT Computing Inc.",
        "period": "July 2023 to March 2024",
        "points": [
            "Supported web-based HRIS applications from planning through live production deployment",
            "Implemented Payroll, Employee Records, and Attendance modules tailored to client requirements",
            "Wrote SQL queries for data corrections and validation, resolving HR and payroll discrepancies",
            "Provided live production support under tight deadlines and ran test cases before and after deployment",
            "Authored user guides and process flows, and delivered user training and client demonstrations",
        ],
    },
    {
        "role": "IT Support Specialist",
        "company": "Philippine Industrial Equipment Technical Institute Inc.",
        "period": "March 2021 to December 2022",
        "points": [
            "Provided on-site and remote IT support for hardware, software, and basic network issues",
            "Delivered Level 1 and 2 support for BSRS, a TESDA-accredited system, to staff and instructors",
            "Built, configured, and maintained desktops and laptops, including upgrades and preventive maintenance",
            "Helped non-technical staff and instructors adopt mobile devices and workplace applications",
        ],
    },
]

CREDENTIALS = [
    {"name": "ITIL Foundation Certification", "detail": ""},
    {
        "name": "BS in Information Technology",
        "detail": "Cavite State University, Carmona Campus (2017 to 2022)",
    },
]