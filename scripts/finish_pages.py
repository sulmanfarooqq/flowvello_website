"""
finish_pages.py — Completes remaining solution, academy, course pages,
breadcrumbs + cross-sell banners on service/industry pages, and legacy redirects.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_all_pages import (
    ROOT, head, nav, footer, scripts, hero, breadcrumb, cta_split, chatbot,
    build_solution_page, build_hub_page
)

pages_to_write = {}

# ============================================================
# 1. solutions/crm-integration.html
# ============================================================
pages_to_write["solutions/crm-integration.html"] = build_solution_page(
    slug="crm-integration",
    title="CRM Integration",
    eyebrow="SOLUTIONS / CRM INTEGRATION",
    h1="One source of truth across every tool.",
    lead="Stop copying contacts between forms, spreadsheets, ads, and your CRM. We engineer bi-directional CRM syncs for Follow Up Boss, GoHighLevel, HubSpot, kvCORE, and Salesforce.",
    problem_cards=[
        ("fa-unlink", "Disconnected Systems", "Your website forms, Meta Lead Ads, calendar bookings, and billing tools all hold separate fragments of customer data."),
        ("fa-clone", "Duplicate Records", "Without phone and email normalisation, the same prospect gets created 3 times with conflicting notes and owners."),
        ("fa-eye-slash", "Zero Attribution", "Marketing spends budget on ads, but UTM parameters and campaign IDs never reach the CRM deal record."),
    ],
    workflow_steps=[
        ("01", "fa-sitemap", "Field & Schema Mapping", "We audit every field across your forms, ad platforms, and CRM to build a clean canonical data schema."),
        ("02", "fa-plug", "Webhook & API Wiring", "Real-time webhooks and REST/GraphQL APIs connect your lead sources, calendar, and billing stack directly to your CRM."),
        ("03", "fa-fingerprint", "Deduplication & Normalisation", "E.164 phone formatting, lowercase email matching, and upsert logic prevent duplicate contacts."),
        ("04", "fa-exchange-alt", "Bi-Directional Stage Sync", "Deal stage changes in your CRM trigger downstream actions in Slack, billing, onboarding, and email."),
        ("05", "fa-shield-alt", "Retry & Dead-Letter Queue", "Failed API calls are retried automatically with exponential backoff and logged for instant inspection."),
        ("06", "fa-tachometer-alt", "Sync Health Monitoring", "Automated alerts notify your ops channel if a token expires or an endpoint returns an error."),
    ],
    features=[
        ("fa-database", "Multi-CRM Expertise", "Follow Up Boss, GoHighLevel, HubSpot, kvCORE, Sierra Interactive, Pipedrive, and Salesforce."),
        ("fa-sync", "Real-Time Two-Way Sync", "Changes in your CRM or downstream apps stay aligned within seconds."),
        ("fa-tags", "Full UTM Attribution", "Source, medium, campaign, ad set, and gclid/fbclid preserved from click to closed deal."),
        ("fa-broom", "Automated Data Hygiene", "Phone formatting, email validation, and duplicate merging built into every pipeline."),
        ("fa-bell", "Error Alerting", "Instant Slack or email alerts if any webhook or API sync fails."),
        ("fa-file-alt", "Schema Documentation", "Complete field-map documentation delivered so your team understands every connection."),
    ],
    services_links=[
        ("Lead & CRM Automation", "services/lead-crm-automation.html"),
        ("API & Integrations", "services/api-software-integration.html"),
        ("GoHighLevel", "services/gohighlevel.html"),
    ],
    prefix="../"
)

# ============================================================
# 2. academy/how-it-works.html
# ============================================================
def build_academy_how_it_works():
    p = "../"
    content = head(
        "How It Works | Techtox Academy",
        "See how Techtox Academy works: apply, join a small practitioner-led cohort, ship real automation and software projects, and qualify for paid internships.",
        p
    )
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += breadcrumb([("Home", "index.html"), ("Academy", "academy/index.html"), ("How It Works", None)], p)
    content += hero(
        "HOW IT WORKS",
        "From zero fluff to deployable systems.",
        "Four structured stages designed to turn motivated learners into operators who can build, debug, and ship production workflows.",
        p
    )

    steps = [
        ("01", "fa-file-signature", "Apply & Track Selection", "Submit a short application telling us your chosen track, current background, and goals. We review applications weekly and schedule a 15-minute intro call to confirm fit."),
        ("02", "fa-chalkboard-teacher", "Live Practitioner Sessions", "Twice a week, you join small cohorts of 10–15 learners led by active Techtox engineers. Every session focuses on real client-grade tools — Make.com, n8n, APIs, Webflow, Shopify, or Figma."),
        ("03", "fa-laptop-code", "Weekly Build Assignments", "Between sessions, you build real deliverables — webhook pipelines, CRM syncs, landing pages, or ad funnels. Mentors review your actual builds and give line-by-line feedback."),
        ("04", "fa-briefcase", "Portfolio & Paid Internship Path", "You graduate with documented, working systems you can demo to employers or clients. Top 20–30% of each cohort are invited into Techtox's paid internship on live client projects."),
    ]

    content += """
   <!-- ACADEMY PROCESS -->
   <section style="background:#ffffff; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center mb-5">
            <div class="col-lg-7 text-center">
               <span class="wow fadeInUp" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">THE LEARNING JOURNEY</span>
               <h2 class="wow fadeInUp" data-wow-delay="0.1s" style="font-family:'Sora',sans-serif;font-size:40px;font-weight:600;letter-spacing:-1.5px;color:#000;line-height:1.1;">Four steps from learner to builder.</h2>
            </div>
         </div>"""
    for i, (num, icon, title, desc) in enumerate(steps):
        delay = f"0.{i+1}s"
        content += f"""
         <div class="row align-items-start mb-5 wow fadeInUp" data-wow-delay="{delay}">
            <div class="col-lg-1 text-center mb-3 mb-lg-0">
               <div class="process-number" style="width:60px;height:60px;border-radius:50%;background:#000;display:flex;align-items:center;justify-content:center;margin:0 auto;">
                  <span style="font-family:'Sora',sans-serif;font-size:18px;font-weight:700;color:#FF2E3E;">{num}</span>
               </div>
            </div>
            <div class="col-lg-11">
               <div style="border-left:2px solid #f3f4f6;padding-left:32px;padding-bottom:36px;">
                  <i class="fa {icon}" style="font-size:20px;color:#FF2E3E;margin-bottom:12px;display:block;"></i>
                  <h3 style="font-family:'Sora',sans-serif;font-size:22px;font-weight:600;color:#000;letter-spacing:-0.5px;margin-bottom:12px;">{title}</h3>
                  <p style="font-size:15px;color:#6b7280;line-height:1.7;max-width:680px;">{desc}</p>
               </div>
            </div>
         </div>"""
    content += """
      </div>
   </section>

   <!-- COHORT FORMAT -->
   <section style="background:#f9fafb; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center mb-5">
            <div class="col-lg-7 text-center">
               <span class="wow fadeInUp" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">FORMAT & EXPECTATIONS</span>
               <h2 class="wow fadeInUp" data-wow-delay="0.1s" style="font-family:'Sora',sans-serif;font-size:36px;font-weight:600;letter-spacing:-1px;color:#000;">Built for working schedules</h2>
            </div>
         </div>
         <div class="row">
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.1s">
               <div class="feature-light-card" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;height:100%;">
                  <div class="fl-icon" style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa fa-clock"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">8–12 Hours / Week</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">Evening live sessions (PKT) plus flexible async build time so university students and working professionals can keep up.</p>
               </div>
            </div>
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.2s">
               <div class="feature-light-card" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;height:100%;">
                  <div class="fl-icon" style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa fa-comments"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">Direct Slack Access</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">Get unstuck fast with dedicated cohort channels where mentors answer questions and debug workflows with you.</p>
               </div>
            </div>
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.3s">
               <div class="feature-light-card" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;height:100%;">
                  <div class="fl-icon" style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa fa-check-circle"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">Code & Workflow Reviews</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">Every project is reviewed against production standards: naming conventions, error handling, and security hygiene.</p>
               </div>
            </div>
         </div>
         <div class="text-center mt-4 wow fadeInUp" data-wow-delay="0.4s">
            <a href="../academy/apply.html" class="fv-dual-btn">
               <span class="fv-btn-pill">APPLY FOR NEXT COHORT</span>
               <div class="fv-btn-circle"><i class="fa fa-arrow-right arrow-main"></i><i class="fa fa-arrow-right arrow-hover"></i></div>
            </a>
         </div>
      </div>
   </section>"""

    content += "\n" + cta_split(p)
    content += "\n" + chatbot()
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

pages_to_write["academy/how-it-works.html"] = build_academy_how_it_works()

# ============================================================
# 3. academy/apply.html
# ============================================================
def build_academy_apply():
    p = "../"
    content = head(
        "Apply Now | Techtox Academy",
        "Apply to join Techtox Academy's upcoming cohort or paid internship track in AI automation, web development, CRM operations, design, or marketing.",
        p
    )
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += breadcrumb([("Home", "index.html"), ("Academy", "academy/index.html"), ("Apply Now", None)], p)
    content += hero(
        "ACADEMY APPLICATION",
        "Apply for the next cohort.",
        "Tell us which track you want to join and what you want to build. We review applications weekly and follow up within 48 hours.",
        p
    )

    content += """
   <!-- APPLICATION FORM -->
   <section style="background:#0b0f19; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center">
            <div class="col-lg-8">
               <div class="wow fadeInUp" style="background:#111827;border:1px solid rgba(255,255,255,0.08);border-radius:16px;padding:48px;">
                  <span style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:12px;">COHORT & INTERNSHIP INTAKE</span>
                  <h2 style="font-family:'Sora',sans-serif;font-size:32px;font-weight:600;color:#ffffff;letter-spacing:-1px;margin-bottom:12px;">Application Form</h2>
                  <p style="font-size:14px;color:#9ca3af;margin-bottom:32px;line-height:1.6;">Pricing and cohort dates are shared after reviewing your selected track. No payment is required to apply.</p>

                  <form id="academyApplyForm">
                     <div class="row">
                        <div class="col-md-6 mb-4">
                           <label for="appName" style="color:#e5e7eb;font-size:13px;font-weight:600;margin-bottom:8px;display:block;">Full Name *</label>
                           <input type="text" id="appName" name="name" required placeholder="Your full name" style="width:100%;padding:12px 16px;background:#0b0f19;border:1px solid rgba(255,255,255,0.12);border-radius:8px;color:#fff;font-size:14px;">
                        </div>
                        <div class="col-md-6 mb-4">
                           <label for="appEmail" style="color:#e5e7eb;font-size:13px;font-weight:600;margin-bottom:8px;display:block;">Email Address *</label>
                           <input type="email" id="appEmail" name="email" required placeholder="you@example.com" style="width:100%;padding:12px 16px;background:#0b0f19;border:1px solid rgba(255,255,255,0.12);border-radius:8px;color:#fff;font-size:14px;">
                        </div>
                        <div class="col-md-6 mb-4">
                           <label for="appPhone" style="color:#e5e7eb;font-size:13px;font-weight:600;margin-bottom:8px;display:block;">WhatsApp / Phone *</label>
                           <input type="tel" id="appPhone" name="phone" required placeholder="+92 300 0000000" style="width:100%;padding:12px 16px;background:#0b0f19;border:1px solid rgba(255,255,255,0.12);border-radius:8px;color:#fff;font-size:14px;">
                        </div>
                        <div class="col-md-6 mb-4">
                           <label for="appTrack" style="color:#e5e7eb;font-size:13px;font-weight:600;margin-bottom:8px;display:block;">Track / Course *</label>
                           <select id="appTrack" name="track" required style="width:100%;padding:12px 16px;background:#0b0f19;border:1px solid rgba(255,255,255,0.12);border-radius:8px;color:#fff;font-size:14px;">
                              <option value="">Select a track...</option>
                              <option value="AI & Automation">AI &amp; Automation</option>
                              <option value="No-Code Tools">No-Code Tools</option>
                              <option value="CRM & Sales Ops">CRM &amp; Sales Ops</option>
                              <option value="Web Development">Web Development</option>
                              <option value="Graphic Design">Graphic Design</option>
                              <option value="Digital Marketing">Digital Marketing</option>
                              <option value="Shopify E-Commerce">Shopify E-Commerce</option>
                              <option value="Paid Internship">Paid Internship</option>
                           </select>
                        </div>
                        <div class="col-md-12 mb-4">
                           <label for="appLevel" style="color:#e5e7eb;font-size:13px;font-weight:600;margin-bottom:8px;display:block;">Current Experience Level *</label>
                           <select id="appLevel" name="level" required style="width:100%;padding:12px 16px;background:#0b0f19;border:1px solid rgba(255,255,255,0.12);border-radius:8px;color:#fff;font-size:14px;">
                              <option value="">Select experience level...</option>
                              <option value="Complete Beginner">Complete Beginner (0–3 months)</option>
                              <option value="Intermediate">Intermediate (built a few projects)</option>
                              <option value="Advanced">Advanced (looking for live client systems)</option>
                           </select>
                        </div>
                        <div class="col-md-12 mb-4">
                           <label for="appWhy" style="color:#e5e7eb;font-size:13px;font-weight:600;margin-bottom:8px;display:block;">What do you want to build or achieve? *</label>
                           <textarea id="appWhy" name="why" rows="4" required placeholder="Briefly describe your background and what you want to learn..." style="width:100%;padding:12px 16px;background:#0b0f19;border:1px solid rgba(255,255,255,0.12);border-radius:8px;color:#fff;font-size:14px;"></textarea>
                        </div>
                     </div>

                     <div class="d-flex flex-wrap align-items-center justify-content-between mt-2">
                        <button type="submit" class="fv-dual-btn" style="border:none;background:transparent;padding:0;cursor:pointer;">
                           <span class="fv-btn-pill">SUBMIT APPLICATION</span>
                           <div class="fv-btn-circle"><i class="fa fa-arrow-right arrow-main"></i><i class="fa fa-arrow-right arrow-hover"></i></div>
                        </button>
                        <a href="https://wa.me/923425034517" target="_blank" rel="noopener" style="color:#9ca3af;font-size:13px;text-decoration:none;margin-top:12px;">
                           <i class="fab fa-whatsapp" style="color:#FF2E3E;margin-right:6px;"></i> Prefer WhatsApp? Message +92 342 5034517
                        </a>
                     </div>
                     <div id="applySuccessMsg" style="display:none;margin-top:24px;padding:16px 20px;background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.4);border-radius:8px;color:#6ee7b7;font-size:14px;">
                        <i class="fa fa-check-circle" style="margin-right:8px;"></i> Application prepared! Opening WhatsApp / email confirmation — our team will follow up within 48 hours.
                     </div>
                  </form>
               </div>
            </div>
         </div>
      </div>
   </section>

   <script>
   document.getElementById('academyApplyForm').addEventListener('submit', function(e) {
      e.preventDefault();
      var name = document.getElementById('appName').value.trim();
      var email = document.getElementById('appEmail').value.trim();
      var phone = document.getElementById('appPhone').value.trim();
      var track = document.getElementById('appTrack').value;
      var level = document.getElementById('appLevel').value;
      var why = document.getElementById('appWhy').value.trim();
      var subject = encodeURIComponent('Techtox Academy Application: ' + track + ' - ' + name);
      var body = encodeURIComponent('Name: ' + name + '\\nEmail: ' + email + '\\nWhatsApp: ' + phone + '\\nTrack: ' + track + '\\nLevel: ' + level + '\\nGoals:\\n' + why);
      document.getElementById('applySuccessMsg').style.display = 'block';
      window.location.href = 'mailto:contact@techtox.co?subject=' + subject + '&body=' + body;
   });
   </script>"""

    content += "\n" + chatbot()
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

pages_to_write["academy/apply.html"] = build_academy_apply()

# ============================================================
# 4. 7 Individual Course Pages + Update academy/courses/index.html
# ============================================================
COURSES = [
    {
        "slug": "ai-automation",
        "icon": "fa-robot",
        "title": "AI & Automation",
        "eyebrow": "ACADEMY / COURSE",
        "h1": "Master Make.com, n8n, and AI Agents.",
        "lead": "Learn how to architect webhook pipelines, API integrations, and production AI workflows used by international agencies and operators.",
        "duration": "8 Weeks • Part-Time",
        "modules": [
            ("01", "fa-plug", "Webhooks & REST APIs", "HTTP methods, JSON payloads, authentication headers, and custom webhook endpoints."),
            ("02", "fa-cogs", "Make.com Engineering", "Routers, iterators, aggregators, error handlers, and data stores for resilient scenarios."),
            ("03", "fa-project-diagram", "n8n Self-Hosted Workflows", "Node-based automation, JavaScript code nodes, and queue mode scaling."),
            ("04", "fa-brain", "LLM & OpenAI Integration", "Structured JSON outputs, prompt chaining, classification, and RAG knowledge bases."),
            ("05", "fa-phone-alt", "AI Voice & Chat Agents", "Connecting voice/chat agents to live calendars and CRMs with human fallback."),
            ("06", "fa-rocket", "Capstone Production System", "Build, stress-test, and document a full speed-to-lead system for your portfolio."),
        ]
    },
    {
        "slug": "no-code-tools",
        "icon": "fa-tools",
        "title": "No-Code Tools",
        "eyebrow": "ACADEMY / COURSE",
        "h1": "Build full business systems without code.",
        "lead": "Combine Zapier, Airtable, Notion, and Webflow to ship internal tools, client portals, and automated operations fast.",
        "duration": "6 Weeks • Part-Time",
        "modules": [
            ("01", "fa-table", "Relational Databases in Airtable", "Linked records, rollups, formulas, and interface views for operations teams."),
            ("02", "fa-bolt", "Zapier Multi-Step Zaps", "Triggers, filters, formatters, paths, and webhook steps."),
            ("03", "fa-book", "Notion Operating Systems", "Client portals, SOP wikis, and sprint trackers connected via API."),
            ("04", "fa-globe", "Webflow & Landing Pages", "Responsive CMS collections, form captures, and SEO fundamentals."),
            ("05", "fa-sync", "Cross-Tool Syncing", "Keeping forms, billing, and project boards aligned automatically."),
            ("06", "fa-suitcase", "Capstone Operations Hub", "Deliver a working client-onboarding and project-tracking system."),
        ]
    },
    {
        "slug": "crm-sales-ops",
        "icon": "fa-filter",
        "title": "CRM & Sales Ops",
        "eyebrow": "ACADEMY / COURSE",
        "h1": "Architect high-converting CRM pipelines.",
        "lead": "Configure GoHighLevel, HubSpot, and Follow Up Boss with automated lead routing, attribution tracking, and follow-up cadences.",
        "duration": "6 Weeks • Part-Time",
        "modules": [
            ("01", "fa-sitemap", "Pipeline & Stage Design", "Structuring deal stages, custom properties, and SLA timers for sales teams."),
            ("02", "fa-users-cog", "Lead Routing & Round-Robin", "Territory rules, agent availability, and instant Slack/WhatsApp notifications."),
            ("03", "fa-envelope-open-text", "Multi-Channel Follow-Up", "SMS, email, and calendar booking sequences that react to prospect behaviour."),
            ("04", "fa-tags", "UTM & Revenue Attribution", "Tracking ad spend through to closed deals without losing source data."),
            ("05", "fa-chart-pie", "Sales Dashboards & Reporting", "Response latency, conversion rates, and pipeline velocity metrics."),
            ("06", "fa-rocket", "Capstone CRM Build", "Deploy a complete real-estate or B2B sales pipeline from scratch."),
        ]
    },
    {
        "slug": "web-development",
        "icon": "fa-code",
        "title": "Web Development",
        "eyebrow": "ACADEMY / COURSE",
        "h1": "Ship fast, accessible, production websites.",
        "lead": "Master semantic HTML5, modern CSS, JavaScript, WordPress, and API integrations — from first layout to live deployment.",
        "duration": "10 Weeks • Part-Time",
        "modules": [
            ("01", "fa-html5", "Semantic HTML5 & Accessibility", "Document structure, landmarks, forms, WCAG contrast, and keyboard navigation."),
            ("02", "fa-css3-alt", "Modern CSS & Responsive Grids", "Flexbox, CSS Grid, Bootstrap utilities, and mobile-first breakpoints."),
            ("03", "fa-js", "JavaScript & DOM Interaction", "Events, fetch API, async form handling, and clean modular scripts."),
            ("04", "fa-wordpress", "WordPress & CMS Architecture", "Custom themes, performance optimisation, and clean content modelling."),
            ("05", "fa-search", "Technical SEO & Performance", "Core Web Vitals, meta tags, Open Graph, schema markup, and sitemaps."),
            ("06", "fa-rocket", "Capstone Production Launch", "Build, audit, and deploy a multi-page marketing site with live forms."),
        ]
    },
    {
        "slug": "graphic-design",
        "icon": "fa-pen-nib",
        "title": "Graphic Design",
        "eyebrow": "ACADEMY / COURSE",
        "h1": "Design brand systems that earn trust.",
        "lead": "Learn typography, layout hierarchy, Adobe Illustrator, Photoshop, and Figma for real agency client deliverables.",
        "duration": "8 Weeks • Part-Time",
        "modules": [
            ("01", "fa-font", "Typography & Grid Hierarchy", "Type pairing, spacing systems, contrast, and editorial layout rules."),
            ("02", "fa-bezier-curve", "Logo & Brand Identity in Illustrator", "Vector construction, brand marks, colour systems, and brand guidelines."),
            ("03", "fa-image", "Visual Assets in Photoshop", "Compositing, retouching, social graphics, and ad creative production."),
            ("04", "fa-mobile-alt", "UI & Web Mockups in Figma", "Component libraries, auto-layout, and developer-ready handoff."),
            ("05", "fa-bullhorn", "High-Converting Ad Creatives", "Designing static and carousel assets built for Meta and LinkedIn campaigns."),
            ("06", "fa-suitcase", "Capstone Brand & UI Kit", "Deliver a complete brand identity and landing page mockup."),
        ]
    },
    {
        "slug": "digital-marketing",
        "icon": "fa-bullhorn",
        "title": "Digital Marketing",
        "eyebrow": "ACADEMY / COURSE",
        "h1": "Drive qualified pipeline, not vanity clicks.",
        "lead": "Master Meta Ads, Google Ads, email lifecycle flows, SEO, and LinkedIn growth with real tracking and attribution.",
        "duration": "8 Weeks • Part-Time",
        "modules": [
            ("01", "fa-ad", "Meta Ads & Lead Generation", "Campaign structure, audience targeting, lead forms, and creative testing."),
            ("02", "fa-search-dollar", "Google Search & Intent Capture", "Keyword research, match types, ad copy, and conversion tracking."),
            ("03", "fa-envelope-open-text", "Email Marketing & Automation", "Welcome, nurture, and reactivation flows with segmentation."),
            ("04", "fa-linkedin", "LinkedIn B2B Growth", "Profile positioning, outbound messaging, and content distribution."),
            ("05", "fa-chart-line", "GA4, Pixels & Attribution", "UTM discipline, conversion events, and CAC/ROAS reporting."),
            ("06", "fa-rocket", "Capstone Funnel Blueprint", "Design and launch a full-funnel acquisition and tracking plan."),
        ]
    },
    {
        "slug": "shopify-ecommerce",
        "icon": "fab fa-shopify",
        "title": "Shopify E-Commerce",
        "eyebrow": "ACADEMY / COURSE",
        "h1": "Build & automate Shopify stores that convert.",
        "lead": "Learn store architecture, theme customisation, inventory automation, and Klaviyo email flows from scratch.",
        "duration": "6 Weeks • Part-Time",
        "modules": [
            ("01", "fa-store", "Shopify Store Architecture", "Catalogues, collections, variants, shipping zones, and payment gateways."),
            ("02", "fa-paint-brush", "Theme Customisation & UX", "Product page conversion anatomy, mobile checkout, and trust signals."),
            ("03", "fa-boxes", "Inventory & Fulfilment Automation", "Order routing, supplier sync, and low-stock notifications."),
            ("04", "fa-envelope", "Klaviyo Retention Flows", "Abandoned cart, browse abandonment, post-purchase, and win-back."),
            ("05", "fa-chart-bar", "Store Analytics & CRO", "Funnel drop-off analysis, AOV optimisation, and pixel setup."),
            ("06", "fa-rocket", "Capstone Store Launch", "Build a complete demo storefront with live automated email flows."),
        ]
    },
]

def build_course_page(c):
    p = "../../"
    content = head(f"{c['title']} Course | Techtox Academy", c["lead"], p)
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += breadcrumb([("Home", "index.html"), ("Academy", "academy/index.html"), ("Courses", "academy/courses/index.html"), (c["title"], None)], p)
    content += hero(c["eyebrow"], c["h1"], c["lead"], p)

    content += f"""
   <!-- COURSE OVERVIEW -->
   <section style="background:#ffffff; padding: 60px 0;">
      <div class="container">
         <div class="row text-center">
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.1s">
               <div class="feature-light-card" style="background:#f9fafb;border:1px solid #e5e7eb;border-radius:12px;padding:24px;">
                  <div class="fl-icon" style="font-size:22px;color:#FF2E3E;margin-bottom:10px;"><i class="fa fa-clock"></i></div>
                  <h4 style="font-size:16px;font-weight:600;color:#000;margin-bottom:6px;">Duration</h4>
                  <p style="font-size:14px;color:#6b7280;margin:0;">{c['duration']}</p>
               </div>
            </div>
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.2s">
               <div class="feature-light-card" style="background:#f9fafb;border:1px solid #e5e7eb;border-radius:12px;padding:24px;">
                  <div class="fl-icon" style="font-size:22px;color:#FF2E3E;margin-bottom:10px;"><i class="fa fa-users"></i></div>
                  <h4 style="font-size:16px;font-weight:600;color:#000;margin-bottom:6px;">Format</h4>
                  <p style="font-size:14px;color:#6b7280;margin:0;">Live Sessions + Mentor Review</p>
               </div>
            </div>
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.3s">
               <div class="feature-light-card" style="background:#f9fafb;border:1px solid #e5e7eb;border-radius:12px;padding:24px;">
                  <div class="fl-icon" style="font-size:22px;color:#FF2E3E;margin-bottom:10px;"><i class="fa fa-tag"></i></div>
                  <h4 style="font-size:16px;font-weight:600;color:#000;margin-bottom:6px;">Tuition</h4>
                  <p style="font-size:14px;color:#6b7280;margin:0;">Apply to get cohort pricing</p>
               </div>
            </div>
         </div>
      </div>
   </section>

   <!-- CURRICULUM MODULES -->
   <section class="shadcn-dark-grid" style="background:#0a0a0a; padding: 80px 0; position:relative; overflow:hidden;">
      <div style="position:absolute;top:0;left:0;right:0;bottom:0;background-image:radial-gradient(circle at 1px 1px,rgba(255,255,255,0.03) 1px,transparent 0);background-size:40px 40px;"></div>
      <div class="container" style="position:relative;">
         <div class="row justify-content-center mb-5">
            <div class="col-lg-7 text-center">
               <span class="wow fadeInUp" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">CURRICULUM</span>
               <h2 class="wow fadeInUp" data-wow-delay="0.1s" style="font-family:'Sora',sans-serif;font-size:36px;font-weight:600;letter-spacing:-1px;color:#ffffff;">What you will build</h2>
            </div>
         </div>
         <div class="row">"""
    for i, (num, icon, mtitle, mdesc) in enumerate(c["modules"]):
        delay = f"0.{(i%3)+1}s"
        content += f"""
            <div class="col-md-6 col-lg-4 mb-4 wow fadeInUp" data-wow-delay="{delay}">
               <div class="workflow-step-card" style="background:#111;border:1px solid rgba(255,255,255,0.08);border-radius:12px;padding:28px;height:100%;">
                  <div style="display:flex;align-items:center;margin-bottom:16px;">
                     <span style="font-family:'Sora',sans-serif;font-size:32px;font-weight:700;color:#FF2E3E;margin-right:12px;line-height:1;">{num}</span>
                     <i class="fa {icon}" style="font-size:18px;color:rgba(255,255,255,0.4);"></i>
                  </div>
                  <h4 style="font-size:16px;font-weight:600;color:#fff;margin-bottom:10px;">{mtitle}</h4>
                  <p style="font-size:14px;color:rgba(255,255,255,0.5);line-height:1.6;">{mdesc}</p>
               </div>
            </div>"""
    content += f"""
         </div>
         <div class="text-center mt-4 wow fadeInUp">
            <a href="{p}academy/apply.html" class="fv-dual-btn">
               <span class="fv-btn-pill">APPLY FOR THIS COURSE</span>
               <div class="fv-btn-circle"><i class="fa fa-arrow-right arrow-main"></i><i class="fa fa-arrow-right arrow-hover"></i></div>
            </a>
         </div>
      </div>
   </section>"""

    content += "\n" + cta_split(p)
    content += "\n" + chatbot()
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

for c in COURSES:
    pages_to_write[f"academy/courses/{c['slug']}.html"] = build_course_page(c)

# Update academy/courses/index.html to link to each course page
pages_to_write["academy/courses/index.html"] = build_hub_page(
    "Courses | Techtox Academy",
    "Browse all Techtox Academy courses: AI automation, no-code tools, CRM operations, web development, graphic design, digital marketing, and Shopify e-commerce.",
    "ALL COURSES",
    "Pick a track. Build real skills.",
    "Every course is project-based. You finish with a deployable system in your portfolio, not a certificate collecting dust. Contact us for cohort pricing.",
    [
        ("fa-robot", "AI & Automation", "Build Make.com scenarios, n8n workflows, OpenAI integrations, and voice AI agents from scratch.", "academy/courses/ai-automation.html"),
        ("fa-tools", "No-Code Tools", "Zapier, Airtable, Notion, Webflow — build full business systems without writing code.", "academy/courses/no-code-tools.html"),
        ("fa-filter", "CRM & Sales Ops", "Configure Follow Up Boss, GoHighLevel, and HubSpot. Build pipelines, automations, and reports.", "academy/courses/crm-sales-ops.html"),
        ("fa-code", "Web Development", "HTML, CSS, JavaScript, WordPress, and Shopify — from first page to deployed product.", "academy/courses/web-development.html"),
        ("fa-pen-nib", "Graphic Design", "Adobe Illustrator, Photoshop, Figma — brand identity, marketing materials, and UI mockups.", "academy/courses/graphic-design.html"),
        ("fa-bullhorn", "Digital Marketing", "Meta Ads, Google Ads, SEO, email marketing, and LinkedIn growth for B2B and B2C.", "academy/courses/digital-marketing.html"),
        ("fab fa-shopify", "Shopify E-Commerce", "Build, launch, and scale a Shopify store with product automation and email flows.", "academy/courses/shopify-ecommerce.html"),
    ],
    prefix="../../"
)

# ============================================================
# 5. Legacy root stubs -> clean redirect pages
# ============================================================
for slug in ["lead-crm-automation", "ai-voice-workflow-agents"]:
    target = f"services/{slug}.html"
    pages_to_write[f"{slug}.html"] = f"""<!DOCTYPE html>
<html lang="en">
<head>
   <meta charset="UTF-8">
   <meta http-equiv="refresh" content="0; url={target}">
   <link rel="canonical" href="https://techtox.co/{target}">
   <title>Redirecting... | Techtox</title>
</head>
<body>
   <p>Redirecting to <a href="{target}">{target}</a>...</p>
</body>
</html>
"""

# Write all pages
for rel_path, html_content in pages_to_write.items():
    full_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    open(full_path, 'w', encoding='utf-8').write(html_content)
    print(f"OK written: {rel_path}")

# ============================================================
# 6. Add Breadcrumb + Cross-Sell Banner to Services & Industries
# ============================================================
CROSS_SELL_HTML = """
   <!-- REAL ESTATE FLAGSHIP CROSS-SELL -->
   <section style="background:#f9fafb; border-top:1px solid #e5e7eb; padding:48px 0;">
      <div class="container text-center">
         <p style="font-family:'Sora',sans-serif; font-size:15px; color:#6b7280; margin-bottom:16px;">
            See how this works in practice for real estate operators
         </p>
         <a href="../industries/real-estate.html" class="fv-dual-btn">
            <span class="fv-btn-pill">VIEW REAL ESTATE FLAGSHIP</span>
            <div class="fv-btn-circle"><i class="fa fa-arrow-right arrow-main"></i><i class="fa fa-arrow-right arrow-hover"></i></div>
         </a>
      </div>
   </section>
"""

def nice_name(filename):
    base = filename.replace('.html', '')
    return ' '.join(w.capitalize() if w not in ['ai', 'crm', 'api', 'ui', 'ux', '3d', 'vfx', 'b2b', 'saas'] else w.upper() for w in base.split('-'))

svc_updated = 0
for fn in sorted(os.listdir(os.path.join(ROOT, "services"))):
    if not fn.endswith(".html") or fn == "index.html":
        continue
    fp = os.path.join(ROOT, "services", fn)
    c = open(fp, 'r', encoding='utf-8', errors='ignore').read()
    changed = False

    if 'aria-label="breadcrumb"' not in c:
        name = nice_name(fn)
        bc = f"""\n   <nav aria-label="breadcrumb" style="padding: 12px 0; border-bottom: 1px solid #f3f4f6; background:#fff; margin-top:76px;">
      <div class="container">
         <ol class="breadcrumb" style="margin:0; background:transparent; padding:0; font-family:'Sora',sans-serif; font-size:13px;">
            <li class="breadcrumb-item"><a href="../index.html" style="color:#FF2E3E;">Home</a></li>
            <li class="breadcrumb-item"><a href="../services.html" style="color:#FF2E3E;">Services</a></li>
            <li class="breadcrumb-item active" style="color:#6b7280;">{name}</li>
         </ol>
      </div>
   </nav>\n"""
        nav_end = c.find('</nav>')
        if nav_end != -1:
            pos = nav_end + len('</nav>')
            c = c[:pos] + bc + c[pos:]
            changed = True

    if 'VIEW REAL ESTATE FLAGSHIP' not in c:
        footer_pos = c.find('<footer')
        if footer_pos != -1:
            # Find comment before footer if any
            c = c[:footer_pos] + CROSS_SELL_HTML + c[footer_pos:]
            changed = True

    if changed:
        open(fp, 'w', encoding='utf-8').write(c)
        svc_updated += 1

ind_updated = 0
for fn in sorted(os.listdir(os.path.join(ROOT, "industries"))):
    if not fn.endswith(".html"):
        continue
    fp = os.path.join(ROOT, "industries", fn)
    c = open(fp, 'r', encoding='utf-8', errors='ignore').read()
    changed = False

    if 'aria-label="breadcrumb"' not in c:
        name = nice_name(fn)
        bc = f"""\n   <nav aria-label="breadcrumb" style="padding: 12px 0; border-bottom: 1px solid #f3f4f6; background:#fff; margin-top:76px;">
      <div class="container">
         <ol class="breadcrumb" style="margin:0; background:transparent; padding:0; font-family:'Sora',sans-serif; font-size:13px;">
            <li class="breadcrumb-item"><a href="../index.html" style="color:#FF2E3E;">Home</a></li>
            <li class="breadcrumb-item"><a href="../industries.html" style="color:#FF2E3E;">Industries</a></li>
            <li class="breadcrumb-item active" style="color:#6b7280;">{name}</li>
         </ol>
      </div>
   </nav>\n"""
        nav_end = c.find('</nav>')
        if nav_end != -1:
            pos = nav_end + len('</nav>')
            c = c[:pos] + bc + c[pos:]
            changed = True

    if fn != "real-estate.html" and 'VIEW REAL ESTATE FLAGSHIP' not in c:
        footer_pos = c.find('<footer')
        if footer_pos != -1:
            c = c[:footer_pos] + CROSS_SELL_HTML + c[footer_pos:]
            changed = True

    if changed:
        open(fp, 'w', encoding='utf-8').write(c)
        ind_updated += 1

print(f"OK breadcrumbs/cross-sell added: {svc_updated} service pages, {ind_updated} industry pages")
