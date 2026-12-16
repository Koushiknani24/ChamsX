# CHAMSX content — single source for the site and the Framer CMS CSVs
SITE_URL = "https://www.chamsx.com"   # TODO confirm the real domain before publishing
LINKEDIN = "https://www.linkedin.com/in/koushik-vulli-45bba3355/"
ADDRESS_LINES = ["24-79-43, Sanath Nagar, Old Gajuwaka", "Visakhapatnam, Andhra Pradesh, India"]
ASSOCIATED = [("CHAMS Construction", "https://chamsconstruction.com"), ("CHAMS Offshore", "https://chamsoffshore.com")]
# Official logos supplied by the user (CHAMS logo book, 2026-12-16). Shown unaltered: trimmed and scaled only.
ECOSYSTEM = [
 {"name": "CHAMS Construction", "url": "https://chamsconstruction.com", "industry": "Construction &amp; Infrastructure", "logo": "chams-construction", "w": 640, "h": 313},
 {"name": "CHAMS Offshore", "url": "https://chamsoffshore.com", "industry": "Offshore Engineering", "logo": "chams-offshore", "w": 640, "h": 530},
]
SHOW_ASSOCIATED = True  # set False if the relationship is not confirmed

ICONS = {
 "web": '<rect x="2" y="4" width="15" height="11" rx="2"/><path d="M6 19h7M9.5 15v4"/><rect x="17" y="9" width="5" height="11" rx="1.5"/><path d="M19.5 17.5h0"/>',
 "ai": '<path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><path d="M12 7.5 13.4 10.6 16.5 12 13.4 13.4 12 16.5 10.6 13.4 7.5 12 10.6 10.6Z"/><path d="m5.6 5.6 1.4 1.4M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/>',
 "software": '<path d="m12 2 9 5-9 5-9-5 9-5Z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/>',
 "automation": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4.5a3 3 0 0 1 3 3V14"/><path d="m15.5 12 2 2 2-2"/><path d="M14 17.5H9.5a3 3 0 0 1-3-3V10"/>',
 "cloud": '<path d="M7 18a4.5 4.5 0 0 1-.6-8.96A6 6 0 0 1 18 8.5a4.5 4.5 0 0 1-.5 9.5H7Z"/><path d="M12 11v5M9.5 13.5 12 11l2.5 2.5"/>',
 "data": '<path d="M3 21h18"/><rect x="5" y="11" width="3" height="7" rx="1"/><rect x="10.5" y="7" width="3" height="11" rx="1"/><rect x="16" y="3" width="3" height="15" rx="1"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>',
 "spark": '<path d="M12 2.5 14 9l6.5 2-6.5 2-2 6.5-2-6.5-6.5-2L10 9Z"/>',
 "scale": '<path d="M4 20h16"/><path d="M6 16V12M10 16V9M14 16V6M18 16V3"/><path d="m15 3 3-1 1 3"/>',
 "partner": '<circle cx="8" cy="8" r="3"/><circle cx="16" cy="8" r="3"/><path d="M3 20c0-3 2.2-5.5 5-5.5s5 2.5 5 5.5M11 20c0-3 2.2-5.5 5-5.5s5 2.5 5 5.5"/>',
 "rocket": '<path d="M5 15c-1.5 1.3-2 4-2 6 2 0 4.7-.5 6-2"/><path d="M9 15 6.5 12.5C8 8 11.5 3.5 20.5 3.5 20.5 12.5 16 16 11.5 17.5L9 15Z"/><circle cx="15" cy="9" r="1.6"/>',
 "health": '<path d="M20.5 8.5c0 5.5-8.5 11-8.5 11S3.5 14 3.5 8.5A4.5 4.5 0 0 1 12 6.3a4.5 4.5 0 0 1 8.5 2.2Z"/><path d="M7 11h2.5l1.5-2.5 2 5 1.5-2.5H17"/>',
 "education": '<path d="m2 9 10-5 10 5-10 5L2 9Z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/>',
 "realestate": '<path d="M3 21h18"/><path d="M5 21V8l7-5 7 5v13"/><path d="M9.5 21v-6h5v6"/><path d="M9.5 10.5h0M14.5 10.5h0"/>',
 "retail": '<path d="M3 4h2l2.2 11h11l2-8H6"/><circle cx="9" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/>',
 "construction": '<path d="M3 21h18"/><path d="M6 21V6l12-3v3"/><path d="M6 6h14M10 6v15"/><path d="M18 6v5"/><rect x="16" y="11" width="4" height="3" rx=".5"/>',
 "hospitality": '<path d="M3 18h18"/><path d="M4.5 18a7.5 7.5 0 0 1 15 0"/><path d="M12 7.5V5.5M10 5.5h4"/>',
 "logistics": '<path d="M2 6h11v10H2z"/><path d="M13 9h4.5L21 12.5V16h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 "idea": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.6.5 1.1 1.3 1.1 2.2h5c0-.9.5-1.7 1.1-2.2A6 6 0 0 0 12 3Z"/>',
 "research": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.8-4.8"/>',
 "design": '<path d="m12 19 7-7 3 3-7 7-3-3Z"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18l5-5Z"/><path d="m2 2 7.6 7.6"/><circle cx="11" cy="11" r="2"/>',
 "code": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
 "growth": '<path d="M3 17 9 11l4 4 8-8"/><path d="M15 7h6v6"/>',
 "check": '<path d="M5 12.5 10 17 19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "chat": '<path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12Z"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h0"/>',
 "external": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
}

SERVICES = [
 dict(slug="web-mobile-development", num="01", icon="web", title="Web & Mobile Development",
  short="Fast, refined websites, web applications and mobile apps designed around your users and built to grow with your business.",
  intro="We design and engineer digital products people enjoy using, from corporate websites to complex web applications and native-quality mobile apps. Every build starts with your goals and your users, and ends with clean, maintainable code.",
  caps=[("Corporate and business websites","High-performance, SEO-ready websites that present your business with clarity and credibility."),
        ("Custom web applications","Secure, scalable browser-based software tailored to the way your team works."),
        ("E-commerce platforms","Online stores with smooth checkout, inventory and payment integrations."),
        ("Android and iOS applications","Cross-platform and native mobile apps engineered for performance and reliability."),
        ("UI/UX and product design","Research-led interfaces, design systems and prototypes that make complex products simple.")],
  outcomes=[("Performance first","Lightweight builds, optimised assets and strong Core Web Vitals."),("Designed for people","Accessible, responsive interfaces that work on every screen."),("Easy to evolve","Modular architecture and clear documentation for future growth.")]),
 dict(slug="ai-machine-learning", num="02", icon="ai", title="AI & Machine Learning",
  short="Practical AI that solves real business problems: generative AI apps, intelligent assistants, and machine learning built on your data.",
  intro="We help businesses move from AI curiosity to AI capability. We identify where intelligence creates genuine value, then design, build and integrate AI systems that are reliable, measurable and safe to use.",
  caps=[("Generative AI applications","Applications that draft, summarise, search and create using large language models."),
        ("AI agents and intelligent assistants","Assistants that understand context, use your tools and complete multi-step tasks."),
        ("AI chatbot development","Conversational support and sales assistants for websites, apps and messaging channels."),
        ("Machine learning solutions","Custom models for classification, recommendation and forecasting."),
        ("NLP and computer vision","Systems that understand documents, language, images and video."),
        ("Predictive intelligence","Models that anticipate demand, risk and opportunity from historical data.")],
  outcomes=[("Value before hype","We start with the business case, not the model."),("Grounded in your data","Retrieval and fine-tuning approaches that keep answers relevant."),("Responsible by design","Evaluation, guardrails and human oversight built in.")]),
 dict(slug="custom-software-saas", num="03", icon="software", title="Custom Software & SaaS",
  short="Business software and SaaS products engineered around your processes, from first MVP to scalable platform.",
  intro="Off-the-shelf tools rarely fit the way a growing business actually operates. We build custom software and SaaS platforms that match your processes, connect your data and scale as you grow.",
  caps=[("Custom business software","Purpose-built tools that replace spreadsheets and disconnected systems."),
        ("ERP and CRM platforms","Unified operations, customer and sales management tailored to your workflows."),
        ("SaaS development","Multi-tenant products with subscriptions, roles, analytics and admin tooling."),
        ("Business management systems","Dashboards and back-office systems that keep operations visible and under control."),
        ("MVP development","Focused first versions that validate your idea quickly and economically."),
        ("Scalable product engineering","Architecture, refactoring and feature development for products ready to grow.")],
  outcomes=[("Built around you","Software shaped by your processes, not the other way round."),("Ship, learn, improve","Iterative delivery that gets working software in front of users early."),("Room to scale","Cloud-native foundations that handle growth without a rewrite.")]),
 dict(slug="automation-integration", num="04", icon="automation", title="Automation & Integration",
  short="Automate repetitive work and connect your tools so information flows where it is needed, without manual effort.",
  intro="Manual, repetitive work slows teams down and introduces errors. We map your processes, then automate and integrate them so your systems work together and your people can focus on higher-value work.",
  caps=[("Business process automation","Automated approvals, data entry, notifications and document handling."),
        ("WhatsApp and email automation","Timely, personalised customer messaging through the channels they use."),
        ("Workflow automation","Multi-step workflows that run reliably across teams and tools."),
        ("API development","Secure, well-documented APIs that expose your data and services."),
        ("Third-party integrations","Connections between CRMs, payment gateways, ERPs and SaaS tools."),
        ("Intelligent business workflows","Automations enhanced with AI for classification, extraction and routing.")],
  outcomes=[("Hours back every week","Remove repetitive tasks from your team's day."),("Fewer errors","Consistent, rule-based processing with clear audit trails."),("Connected systems","One flow of information instead of many disconnected tools.")]),
 dict(slug="cloud-devops", num="05", icon="cloud", title="Cloud & DevOps",
  short="Secure, reliable cloud infrastructure and delivery pipelines that keep your software fast, available and easy to ship.",
  intro="Great software needs dependable infrastructure. We design, deploy and manage cloud environments and automated delivery pipelines so your applications stay secure, performant and cost-efficient.",
  caps=[("Cloud architecture","Resilient, secure architectures designed for your workload and budget."),
        ("AWS solutions","Compute, storage, databases and serverless services on Amazon Web Services."),
        ("Cloud deployment","Smooth migration and deployment of applications to the cloud."),
        ("Server management","Monitoring, patching, backups and uptime management."),
        ("CI/CD pipelines","Automated testing and deployment for faster, safer releases."),
        ("Infrastructure optimization","Performance tuning and cost optimisation for existing environments.")],
  outcomes=[("Reliable by default","Monitoring, backups and recovery planned from day one."),("Faster releases","Automated pipelines that make shipping routine."),("Cost aware","Right-sized infrastructure that grows only when needed.")]),
 dict(slug="data-digital-intelligence", num="06", icon="data", title="Data & Digital Intelligence",
  short="Turn scattered data into clear dashboards, reliable reports and forecasts that support better decisions.",
  intro="Most businesses already have valuable data, spread across spreadsheets, tools and systems. We bring it together, clean it and turn it into dashboards, reports and predictive insights your team can act on.",
  caps=[("Business intelligence","Unified views of performance across sales, operations and finance."),
        ("Data analytics","Analysis that uncovers trends, inefficiencies and opportunities."),
        ("Interactive dashboards","Real-time, role-based dashboards that are easy to read and share."),
        ("Predictive analytics","Forecasts for demand, revenue, churn and risk."),
        ("Automated reporting","Scheduled reports delivered automatically, without manual compilation."),
        ("Data processing solutions","Pipelines that collect, clean and transform data reliably.")],
  outcomes=[("One source of truth","Consistent numbers everyone can trust."),("Decisions, faster","Insights available when they are needed, not weeks later."),("Forward looking","From what happened to what is likely to happen next.")]),
]

INDUSTRIES = [
 dict(slug="startups", icon="rocket", title="Startups & Emerging Businesses", short="MVPs, SaaS products and scalable platforms that help new ventures launch fast and grow with confidence.",
  solutions=["MVP and prototype development","SaaS product engineering","Investor-ready product demos","AI-powered product features"]),
 dict(slug="healthcare", icon="health", title="Healthcare", short="Appointment systems, patient portals and data tools that simplify care delivery and clinic operations.",
  solutions=["Appointment and booking systems","Patient and clinic portals","Operational dashboards","Secure records workflows"]),
 dict(slug="education", icon="education", title="Education", short="Learning platforms, student management systems and AI tutoring tools for modern institutions.",
  solutions=["Learning management platforms","Student and admissions systems","AI study assistants","Attendance and reporting automation"]),
 dict(slug="real-estate", icon="realestate", title="Real Estate", short="Property listing platforms, CRM systems and lead automation that help teams sell and manage better.",
  solutions=["Property listing websites","Real estate CRM","Lead capture and follow-up automation","Virtual tour integrations"]),
 dict(slug="retail-ecommerce", icon="retail", title="Retail & E-commerce", short="Online stores, inventory systems and personalisation that turn browsers into loyal customers.",
  solutions=["E-commerce platforms","Inventory and order management","Product recommendations","WhatsApp order updates"]),
 dict(slug="construction-engineering", icon="construction", title="Construction & Engineering", short="Project tracking, site reporting and resource management tools for complex, multi-site operations.",
  solutions=["Project and site tracking","Daily progress reporting","Equipment and resource management","Document and approval workflows"]),
 dict(slug="hospitality", icon="hospitality", title="Hospitality", short="Booking engines, guest experience apps and operations dashboards for hotels, restaurants and venues.",
  solutions=["Direct booking platforms","Guest messaging and concierge bots","Reservation management","Revenue and occupancy dashboards"]),
 dict(slug="logistics", icon="logistics", title="Logistics & Operations", short="Fleet tracking, route planning and operations automation that keep goods and teams moving efficiently.",
  solutions=["Shipment and fleet tracking","Route and dispatch planning","Warehouse management","Operations analytics"]),
]

# status: "Demonstration" until the founder confirms a project as completed client or production work.
PROJECTS = [
 dict(slug="ai-news-hub", name="AI News Hub", category="AI & Machine Learning", cats="ai|web", status="Demonstration", mock="news",
  short="An AI-powered news platform that gathers articles from multiple sources, summarises them and organises them by topic.",
  stack=["Python","LLM API","Next.js","PostgreSQL"],
  problem="Keeping up with fast-moving news means scanning many sources and reading long articles to find what matters.",
  approach="The concept collects articles, uses a language model to generate concise summaries and groups related stories by topic, so readers can scan the day's news in minutes.",
  features=["Automated multi-source article collection","AI-generated summaries","Topic clustering and categories","Responsive reading experience"]),
 dict(slug="smart-traffic-accident-prediction", name="Smart Traffic Accident Prediction System", category="Data & Predictive Intelligence", cats="ai|data", status="Demonstration", mock="map",
  short="A machine learning system that analyses traffic and environmental factors to estimate accident risk across road segments.",
  stack=["Python","scikit-learn","Pandas","Flask"],
  problem="Road safety teams need a way to identify high-risk locations and conditions before accidents happen.",
  approach="The system trains a predictive model on historical accident, weather and traffic features, and presents risk levels on an interactive map and dashboard.",
  features=["Predictive risk scoring","Weather and time-of-day factors","Interactive risk map","Model performance reporting"]),
 dict(slug="business-management-dashboard", name="Business Management Dashboard", category="Custom Software", cats="software|data", status="Demonstration", mock="dashboard",
  short="A unified dashboard that brings sales, operations and finance metrics together in one clear, real-time view.",
  stack=["React","Node.js","Chart.js","MongoDB"],
  problem="Business owners often track performance across separate spreadsheets and tools, making it hard to see the full picture.",
  approach="The dashboard consolidates key metrics into role-based views with interactive charts, filters and exportable reports.",
  features=["Real-time KPI overview","Sales and expense tracking","Role-based access","Exportable reports"]),
 dict(slug="ai-business-assistant", name="AI Business Assistant", category="AI & Automation", cats="ai|automation", status="Demonstration", mock="chat",
  short="A conversational assistant that answers customer questions, captures leads and automates routine business enquiries.",
  stack=["LLM API","Python","FastAPI","WhatsApp API"],
  problem="Small teams lose time answering the same questions and miss enquiries that arrive outside working hours.",
  approach="The assistant is grounded in business information, answers common questions instantly, collects lead details and hands complex conversations to a person.",
  features=["Natural conversation","Knowledge-grounded answers","Lead capture","Human handover"]),
 dict(slug="custom-booking-platform", name="Custom Booking Platform", category="Web Application", cats="web|software", status="Demonstration", mock="booking",
  short="A flexible booking platform with real-time availability, online scheduling and automated confirmations.",
  stack=["Next.js","Node.js","PostgreSQL","Email automation"],
  problem="Phone and message-based bookings are slow, error-prone and difficult to manage at scale.",
  approach="The platform shows live availability, lets customers book in a few steps and sends automatic confirmations and reminders, with an admin view for managing schedules.",
  features=["Real-time availability","Online booking and rescheduling","Automated confirmations","Admin scheduling panel"]),
]

WHY = [("compass","Business-First Thinking","We understand business challenges before engineering solutions."),
       ("spark","Intelligent Technology","We leverage modern software engineering and AI to create practical solutions."),
       ("scale","Built to Scale","We prioritize maintainable architecture and scalable technology."),
       ("partner","End-to-End Partnership","From initial idea to deployment and continuous improvement.")]

STEPS = [("Discover","Understand the business, requirements and challenges."),
         ("Strategize","Define scope, technical feasibility and project roadmap."),
         ("Design","Develop the user experience, interface and architecture."),
         ("Engineer","Build and integrate the required software."),
         ("Validate","Test functionality, performance and reliability."),
         ("Launch & Evolve","Deploy, monitor and continuously improve.")]

JOURNEY = [("idea","Idea","Every product starts here. We listen, ask the right questions and shape your concept into a clear vision."),
           ("research","Research","We study your market, users and competitors, and test technical feasibility before a line of code is written."),
           ("design","Design","We map user journeys, create interfaces and define an architecture that can grow with you."),
           ("code","Development","We build in focused iterations, so you can see real progress and give feedback early."),
           ("rocket","Launch","We test thoroughly, deploy securely and get your product into the hands of real users."),
           ("growth","Growth","We measure, learn and improve, adding features and scaling as your product gains traction.")]

IDEA_LIST = ["Startup product development","AI product development","SaaS platform development","MVP engineering","Business innovation","Custom digital solutions"]
ENQUIRY_TYPES = ["Website or Application Development","AI Solution","Custom Software","Automation","SaaS or Startup Product","Other"]
BUDGETS = ["Under ₹1 Lakh","₹1 – 3 Lakh","₹3 – 7 Lakh","₹7 – 15 Lakh","Above ₹15 Lakh","Not sure yet"]
TIMELINES = ["As soon as possible","Within 1 month","1 – 3 months","3 – 6 months","Flexible"]

EMAIL = "chamsx.official@gmail.com"

# Development approach tabs (home + services pages)
TAB_DATA = [
 dict(title="We start by listening.", text="We learn how your business works, who your users are and what success looks like. Workshops, stakeholder conversations and a review of existing systems give us a clear picture of the problem before we propose a solution.",
      card="Discovery brief", bars=[("Goals",".9"),("Users",".75"),("Constraints",".6")], chips=["Workshop","Audit","Brief"], on=0, foot="Output: a shared understanding of the problem."),
 dict(title="A clear plan, before any code.", text="We define scope, validate technical feasibility and shape a realistic roadmap with milestones. You know what will be built, in what order, and why.",
      card="Project roadmap", bars=[("Scope",".85"),("Feasibility",".7"),("Milestones",".8")], chips=["Scope","Stack","Roadmap"], on=1, foot="Output: scope, architecture outline and roadmap."),
 dict(title="Experience and architecture, designed together.", text="We map user journeys, design interfaces and prototypes, and define the system architecture so the product is intuitive to use and solid underneath.",
      card="Design system", bars=[("Journeys",".8"),("Interface",".9"),("Architecture",".7")], chips=["Wireframe","Prototype","UI"], on=2, foot="Output: clickable prototype and technical design."),
 dict(title="Built in focused iterations.", text="We engineer the product in short cycles, integrating APIs, data and AI components as we go, so you can see real progress and give feedback early.",
      card="Sprint board", bars=[("Frontend",".75"),("Backend",".7"),("Integrations",".6")], chips=["Build","Review","Ship"], on=1, foot="Output: working software, delivered incrementally."),
 dict(title="Tested before it reaches users.", text="We test functionality, performance, security and reliability across devices, and fix what we find before launch.",
      card="Quality checks", bars=[("Functional",".95"),("Performance",".85"),("Security",".8")], chips=["Unit","E2E","Load"], on=1, foot="Output: a stable, release-ready build."),
 dict(title="Launch, measure, improve.", text="We deploy securely, monitor how the product performs and keep improving it with you, from new features to scaling the infrastructure.",
      card="Release monitor", bars=[("Deploy",".9"),("Monitoring",".8"),("Iteration",".7")], chips=["Deploy","Monitor","Evolve"], on=0, foot="Output: a live product and an improvement plan."),
]

NUMBERS = [(6,"Core service lines, from web to AI"),(8,"Industries we design solutions for"),(6,"Steps in our delivery process"),(1,"Partner from first idea to launch")]

FAQ = [
 ("What does CHAMSX do?","CHAMSX designs and engineers software, AI solutions, automation, cloud infrastructure and data products. We work across websites and apps, custom business software, SaaS products and intelligent systems."),
 ("Do you work with startups and early-stage ideas?","Yes. Helping founders turn ideas into MVPs and products is a core part of what we do. You do not need a technical background or a detailed specification to start the conversation."),
 ("How does a project start?","Send an enquiry through the contact form. We review it, arrange a discovery conversation to understand your goals, and then share a proposed scope, approach and timeline."),
 ("How much does a project cost?","Every project is different, so cost depends on scope, complexity and timeline. Sharing an approximate budget range in the enquiry form helps us recommend the right approach."),
 ("Can you sign an NDA before we discuss my idea?","Yes. If you would like a non-disclosure agreement before sharing details, let us know and we will arrange one before the conversation."),
 ("Where are you based?","CHAMSX is based in Visakhapatnam, Andhra Pradesh, India, and collaborates with clients remotely."),
]
