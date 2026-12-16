# CHAMSX content — single source for the site and the Framer CMS CSVs
SITE_URL = "https://chamsx.vercel.app"   # TODO switch to the custom domain once it is connected
LINKEDIN = "https://www.linkedin.com/in/koushik-vulli-45bba3355/"
ADDRESS_LINES = ["24-79-43, Sanath Nagar, Old Gajuwaka", "Visakhapatnam, Andhra Pradesh, India"]
# CHAMS Construction / CHAMS Offshore were removed from the site on 2026-12-16 (owner's decision).

# Research partner (owner-approved wording, 2026-12-16). Do not claim formal agreements, joint projects or outcomes.
GARRF = dict(name="GopalKrishna Advanced Rural Research Foundation", short="GARRF", url="https://garrf.in/",
  logo="",  # path under assets/brand/partners/ once the official logo is supplied or approved
  themes=["Artificial Intelligence","Machine Learning","Engineering research","IoT and connected systems","Robotics and automation","Data analytics","Digital engineering","Student research and innovation"])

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
  short="Websites, web applications and mobile apps, from a personal portfolio to a full e-commerce platform, designed around your users and built to grow.",
  intro="We design and engineer digital products people enjoy using. Whether you need a first website for a personal brand, a modern site for an established business or a complex web and mobile application, every build starts with your goals and ends with clean, maintainable code.",
  caps=[("Corporate websites","Credible, fast websites that present an organisation with clarity."),
        ("Business websites","Lead-focused sites for small and growing businesses, easy to update."),
        ("Personal portfolio websites","Personal sites for professionals, creators and freelancers."),
        ("E-commerce platforms","Online stores with smooth checkout, inventory and payments."),
        ("Custom web applications","Browser-based software tailored to the way you work."),
        ("Android and iOS applications","Mobile apps engineered for performance and reliability."),
        ("UI/UX and product design","Research-led interfaces, design systems and prototypes."),
        ("Website redesign and modernization","Faster, clearer, more maintainable versions of existing sites.")],
  uses=["A portfolio website that helps a freelancer win clients","A product catalogue and online store for a local business","A booking web app with an admin dashboard","A companion mobile app for an existing service"],
  aud=["individuals","startups","small","ecommerce","enterprise"],
  outcomes=[("Performance first","Lightweight builds, optimised assets and strong Core Web Vitals."),("Designed for people","Accessible, responsive interfaces that work on every screen."),("Easy to evolve","Modular architecture and clear documentation for future growth.")]),
 dict(slug="ai-machine-learning", num="02", icon="ai", title="AI & Machine Learning",
  short="Practical AI that solves real problems: generative AI apps, agents, assistants and machine learning built on your data.",
  intro="We help people and organisations move from AI curiosity to AI capability. We identify where intelligence creates genuine value, then design, build and integrate AI systems that are reliable, measurable and safe to use.",
  caps=[("Generative AI applications","Apps that draft, summarise, search and create with large language models."),
        ("AI agents","Agents that use your tools and complete multi-step tasks."),
        ("AI chatbots and intelligent assistants","Conversational support for websites, apps and messaging."),
        ("Machine learning models","Custom models for classification, recommendation and forecasting."),
        ("Natural language processing","Systems that understand, extract from and organise text."),
        ("Computer vision","Image and video understanding for inspection, counting and search."),
        ("Predictive intelligence","Models that anticipate demand, risk and opportunity."),
        ("AI-powered business solutions","AI features built into the tools a team already uses.")],
  uses=["A news platform that clusters and summarises stories from many sources","A support assistant grounded in a business's own documents","A risk-prediction model built on historical records","An AI feature inside an existing product"],
  aud=["founders","startups","growing","enterprise","education"],
  outcomes=[("Value before hype","We start with the problem, not the model."),("Grounded in your data","Retrieval and evaluation that keep answers relevant."),("Responsible by design","Guardrails and human oversight built in.")]),
 dict(slug="custom-software-saas", num="03", icon="software", title="Custom Software & SaaS",
  short="Business software and SaaS products engineered around your processes, from a first MVP to a scalable platform.",
  intro="Off-the-shelf tools rarely fit the way a business actually operates. We build custom software and SaaS platforms that match your processes, connect your data and scale as you grow, whether you are validating a first idea or replacing systems that no longer fit.",
  caps=[("Custom business software","Purpose-built tools that replace spreadsheets and disconnected systems."),
        ("SaaS platforms","Multi-tenant products with subscriptions, roles and admin tooling."),
        ("ERP and CRM systems","Operations, customer and sales management shaped to your workflow."),
        ("Management systems","Inventory, staff, booking and records management."),
        ("Internal business applications","Back-office tools that keep a team organised."),
        ("Startup MVP development","Focused first versions that validate an idea quickly."),
        ("Product engineering","Architecture, refactoring and feature work for growing products."),
        ("Custom digital platforms","Marketplaces, portals and platforms built to your model.")],
  uses=["A personal finance planner with a guided monthly workflow","An MVP that lets a founder test an idea with real users","An inventory and billing system for a family-owned shop","A customer portal for an established organisation"],
  aud=["founders","startups","small","growing","enterprise"],
  outcomes=[("Built around you","Software shaped by your process, not the other way round."),("Ship, learn, improve","Working software in front of users early."),("Room to scale","Foundations that handle growth without a rewrite.")]),
 dict(slug="automation-integration", num="04", icon="automation", title="Automation & Integration",
  short="Automate repetitive work and connect your tools so information flows where it is needed, without manual effort.",
  intro="Manual, repetitive work slows people down and introduces errors. We map how work actually happens, then automate and integrate it so your systems talk to each other and your time goes to higher-value work.",
  caps=[("Business workflow automation","Approvals, notifications and hand-offs that run on their own."),
        ("WhatsApp automation","Order updates, reminders and replies on the channel customers use."),
        ("Email automation","Timely, personalised email triggered by real events."),
        ("API development","Secure, documented APIs that expose your data and services."),
        ("Third-party integrations","Connections between CRMs, payment gateways and SaaS tools."),
        ("Process automation","Data entry, document handling and reporting without manual steps."),
        ("AI-powered workflows","Automations that classify, extract and route with AI."),
        ("Application integration","One flow of information across separate applications.")],
  uses=["Automatic WhatsApp order confirmations for an online store","Enquiries routed from a website form into a CRM","Invoices read and filed without manual entry","Weekly reports assembled and emailed automatically"],
  aud=["small","ecommerce","growing","enterprise"],
  outcomes=[("Hours back every week","Repetitive tasks removed from the day."),("Fewer errors","Consistent, rule-based processing with audit trails."),("Connected systems","One source of information instead of many.")]),
 dict(slug="cloud-devops", num="05", icon="cloud", title="Cloud & DevOps",
  short="Secure, reliable cloud infrastructure and delivery pipelines that keep your software fast, available and easy to ship.",
  intro="Good software needs dependable infrastructure. We design, deploy and manage cloud environments and automated delivery pipelines so applications stay secure, performant and cost-efficient as they grow.",
  caps=[("AWS cloud solutions","Compute, storage, databases and serverless on Amazon Web Services."),
        ("Cloud architecture","Resilient architectures designed for your workload and budget."),
        ("Application deployment","Smooth, repeatable deployment to the cloud."),
        ("Server management","Patching, backups and uptime management."),
        ("CI/CD pipelines","Automated testing and deployment for safer releases."),
        ("Infrastructure optimization","Performance tuning and cost control for existing environments."),
        ("Cloud migration","Moving applications and data to the cloud with minimal disruption."),
        ("Application monitoring","Alerts, logs and dashboards that show problems early.")],
  uses=["Deploying a startup's first product with automated releases","Moving an on-premise application to AWS","Cutting cloud cost for an over-provisioned system","Monitoring and alerts for a production app"],
  aud=["startups","growing","enterprise","education"],
  outcomes=[("Reliable by default","Monitoring, backups and recovery planned from day one."),("Faster releases","Pipelines that make shipping routine."),("Cost aware","Right-sized infrastructure that grows only when needed.")]),
 dict(slug="data-digital-intelligence", num="06", icon="data", title="Data & Digital Intelligence",
  short="Turn scattered data into clear dashboards, reliable reports and forecasts that support better decisions.",
  intro="Most organisations already have valuable data, spread across spreadsheets, tools and systems. We bring it together, clean it and turn it into dashboards, reports and predictive insight that people can act on.",
  caps=[("Business intelligence","Unified views of performance across sales, operations and finance."),
        ("Data analytics","Analysis that uncovers trends, inefficiencies and opportunities."),
        ("Interactive dashboards","Role-based dashboards that are easy to read and share."),
        ("Predictive analytics","Forecasts for demand, revenue, churn and risk."),
        ("Automated reporting","Scheduled reports delivered without manual compilation."),
        ("Data processing","Pipelines that collect, clean and transform data reliably."),
        ("Data visualization","Charts and visual stories that make numbers clear."),
        ("Decision-support systems","Tools that bring the right data to each decision.")],
  uses=["A sales and stock dashboard for a small retailer","Automated monthly reports for a growing team","A research dashboard for an academic project","A forecast that helps plan inventory"],
  aud=["small","growing","enterprise","education","ecommerce"],
  outcomes=[("One source of truth","Consistent numbers everyone can trust."),("Decisions, faster","Insight when it is needed, not weeks later."),("Forward looking","From what happened to what is likely next.")]),
]
SUPPORT_NOTE = "Support, maintenance and continuous improvement are available across every service, so what we build keeps working and keeps getting better after launch."

# Businesses we serve: groups cover every type in the owner's list. Each links to relevant services.
AUDIENCES = [
 dict(key="individuals", icon="partner", title="Individuals & personal brands", types=["Individuals","Personal brands","Freelancers","Independent professionals"],
  builds=["Portfolio websites","Personal websites","Booking platforms","Digital presence"], svc=["web-mobile-development","automation-integration"]),
 dict(key="founders", icon="idea", title="Entrepreneurs & first-time founders", types=["Entrepreneurs","First-time founders"],
  builds=["Idea validation","Clickable prototypes","MVP development","AI product features"], svc=["custom-software-saas","ai-machine-learning","web-mobile-development"]),
 dict(key="startups", icon="rocket", title="Startups", types=["Startups"],
  builds=["MVP development","SaaS platforms","AI products","Product engineering","Cloud deployment"], svc=["custom-software-saas","ai-machine-learning","cloud-devops"]),
 dict(key="small", icon="retail", title="Small & local businesses", types=["Small businesses","Family-owned businesses","Local businesses"],
  builds=["Business websites","Customer management","Automation","Inventory systems","Reporting"], svc=["web-mobile-development","custom-software-saas","automation-integration","data-digital-intelligence"]),
 dict(key="ecommerce", icon="retail", title="E-commerce & online businesses", types=["E-commerce businesses","Online businesses"],
  builds=["Online stores","Payment integration","Inventory systems","Customer automation","Analytics"], svc=["web-mobile-development","automation-integration","data-digital-intelligence"]),
 dict(key="growing", icon="growth", title="Medium-sized & growing companies", types=["Medium-sized businesses","Growing companies"],
  builds=["Workflow automation","Custom software","Business analytics","System integration"], svc=["automation-integration","custom-software-saas","data-digital-intelligence"]),
 dict(key="enterprise", icon="scale", title="Established enterprises & organisations", types=["Established enterprises","Organisations"],
  builds=["Custom platforms","Cloud infrastructure","AI implementation","Data intelligence","Operational automation"], svc=["custom-software-saas","cloud-devops","ai-machine-learning","data-digital-intelligence"]),
 dict(key="education", icon="education", title="Education & research", types=["Educational institutions","Research teams"],
  builds=["Research platforms","Digital tools","AI applications","Dashboards","Custom software"], svc=["ai-machine-learning","data-digital-intelligence","custom-software-saas"]),
]

# Genuine projects only. Status must be one of: Completed project, Academic project, Research prototype, Demonstration, Conceptual project.
# Other projects named by the owner (Smart Traffic Accident Prediction, AI Hotel Booking Assistant, ElderEase,
# Java Library Management System, Smart Payment Ring) are added once real descriptions and screenshots are supplied.
PROJECTS = [
 dict(slug="ai-news-hub", name="AI News Hub", flagship=True, category="AI & Machine Learning", cats="ai|data|web", status="Completed project",
  svc=["ai-machine-learning","data-digital-intelligence","web-mobile-development"],
  short="An AI news platform that collects stories from 160+ sources, groups related coverage into events and produces a neutral multi-source summary with credibility, sentiment and bias signals.",
  stack=["Python","Flask","scikit-learn (TF-IDF, cosine similarity)","Sumy TextRank","NLTK","SQLite","JavaScript"],
  live="https://ai-news-hub-project.vercel.app", repo="https://github.com/Koushiknani24/AiNewsHubProject",
  shots=[("ai-news-hub-dashboard","AI News Hub dashboard with live update status, category and sentiment charts and trending stories",1440,900),("ai-news-hub-mobile","AI News Hub on a phone",390,844)],
  problem="Following a story properly means reading many outlets, each with its own framing. Readers rarely have time to compare sources or judge how reliable a report is.",
  approach="A refresh pipeline crawls RSS feeds and news sites on a schedule. Articles are vectorised with TF-IDF and grouped into events by cosine similarity. Each event gets an extractive TextRank summary, a category, sentiment, a source-reliability score and claim-agreement signals, and the results are served through a Flask API to a fast, filterable reading interface.",
  features=["Scheduled multi-source collection from RSS feeds and news sites","Similar-story clustering with TF-IDF and cosine similarity","Neutral multi-source summaries with TextRank","Credibility, fake-news risk, sentiment and bias indicators","Category, country and trending views with search","Bookmarks and filters for credibility, risk and sentiment"]),
 dict(slug="expencheck", name="ExpenCheck", flagship=False, category="Custom Software", cats="software|web|data", status="Completed project",
  svc=["custom-software-saas","web-mobile-development","data-digital-intelligence"],
  short="A personal finance planner with a guided monthly workflow and a live dashboard for income, expenses, savings and budget insights.",
  stack=["React","TypeScript","Vite","Node.js","Express","JWT authentication","Recharts"],
  live="https://expen-check.vercel.app", repo="https://github.com/Koushiknani24/ExpenCheck",
  shots=[("expencheck-overview","ExpenCheck monthly overview with income, expenses, savings and the income allocation pipeline",1440,900),("expencheck-insights","ExpenCheck spending breakdown, recent transactions and smart insights",1440,900),("expencheck-wizard","ExpenCheck six-step monthly planning wizard",1440,900)],
  problem="Budgeting in a spreadsheet is slow, and most finance apps ask for data in an order that doesn't match how people actually plan a month.",
  approach="ExpenCheck walks the user through a month in the same order as a finance sheet (income, essentials, lifestyle, loans, investments and goals), turns the entries into transactions and presents them as a live dashboard with summaries, category charts and recommendations.",
  features=["Secure sign-up and login with JWT sessions","Six-step guided monthly planning wizard","Live summaries for income, expenses, savings and savings rate","Category breakdown, trends and recent transactions","Smart insights and safe-to-spend view","CSV export and PDF monthly statement"]),
]
STATUSES = ["Completed project","Academic project","Research prototype","Demonstration","Conceptual project"]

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

JOURNEY = [("idea","Idea","Every product starts as a single thought. Tell us what you want to exist and who it is for. No specification needed."),
           ("compass","Discovery","We ask the right questions about users, goals and constraints, and shape the idea into a clear problem worth solving."),
           ("research","Research","We study the market and the technology, test feasibility and find the simplest path that works."),
           ("design","Design","User journeys, interface and system architecture take shape as a prototype you can click through."),
           ("code","Engineering","We build in short iterations, integrating data, APIs and AI as needed, so you see real progress early."),
           ("rocket","Launch","Tested, secured and deployed. Your product meets its first real users."),
           ("growth","Growth","We measure, learn and improve, adding features and scaling as the product gains traction.")]

IDEA_LIST = ["Personal projects","Startup products","AI products","SaaS platforms","MVPs","Business innovation","Research tools"]
ENQUIRY_TYPES = ["Personal Project","New Business","Startup","Existing Business","Enterprise","Research / Academic","Other"]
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

NUMBERS = [(6,"Core services, from web to AI"),(18,"Kinds of people and businesses we build for"),(7,"Stages from idea to growth"),(1,"Partner from first idea to launch")]

FAQ = [
 ("What does CHAMSX do?","CHAMSX designs and engineers software, AI solutions, automation, cloud infrastructure and data products. We work across websites and apps, custom business software, SaaS products and intelligent systems."),
 ("Who do you work with?","Individuals, freelancers, first-time founders, startups, small and family-owned businesses, growing companies, established enterprises, and educational and research teams. CHAMSX is not limited to one industry or company size."),
 ("Do you work with early-stage ideas?","Yes. Helping founders turn ideas into MVPs and products is a core part of what we do. You do not need a technical background or a detailed specification to start the conversation."),
 ("How does a project start?","Send an enquiry through the contact form. We review it, arrange a discovery conversation to understand your goals, and then share a proposed scope, approach and timeline."),
 ("How much does a project cost?","Every project is different, so cost depends on scope, complexity and timeline. Sharing an approximate budget range in the enquiry form helps us recommend the right approach."),
 ("Can you sign an NDA before we discuss my idea?","Yes. If you would like a non-disclosure agreement before sharing details, let us know and we will arrange one before the conversation."),
 ("Do you support what you build after launch?","Yes. Support, maintenance and continuous improvement are available across all of our services."),
 ("Where are you based?","CHAMSX is based in Visakhapatnam, Andhra Pradesh, India, and collaborates remotely."),
]
