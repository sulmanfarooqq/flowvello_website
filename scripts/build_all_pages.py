"""
build_all_pages.py — Builds all missing Techtox pages and updates footers.
Generates full production pages matching existing design system.
"""
import os, re

ROOT = r"c:\Users\my\Desktop\chatgpt"

# ============================================================
# SHARED TEMPLATE FUNCTIONS
# ============================================================

def head(title, desc, prefix="", canonical=""):
    """Generate full <head> block."""
    canon = canonical or f"https://techtox.co/{prefix.replace('../','')}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
   <meta charset="UTF-8">
   <meta name="viewport" content="width=device-width, initial-scale=1.0">
   <meta http-equiv="X-UA-Compatible" content="ie=edge">
   <meta name="description" content="{desc}">
   <meta property="og:title" content="{title}">
   <meta property="og:description" content="{desc}">
   <meta property="og:type" content="website">
   <link rel="canonical" href="{canon}">
   <link rel="shortcut icon" href="{prefix}img/softoweb.png">
   <link rel="preconnect" href="https://fonts.gstatic.com">
   <link href="https://fonts.googleapis.com/css2?family=Sora:wght@100;200;300;400;500;600;700;800&display=swap" rel="stylesheet">
   <link rel="stylesheet" href="{prefix}css/bootstrap.css">
   <link rel="stylesheet" href="{prefix}css/animate.css">
   <link rel="stylesheet" href="{prefix}css/owl.carousel.min.css">
   <link rel="stylesheet" href="{prefix}css/owl.theme.default.min.css">
   <link rel="stylesheet" href="{prefix}css/magnific-popup.css">
   <link rel="stylesheet" href="{prefix}css/custom.css">
   <link rel="stylesheet" href="{prefix}css/index.css">
   <link rel="stylesheet" href="{prefix}css/service.css">
   <link rel="stylesheet" href="{prefix}css/chatbot.css">
   <title>{title}</title>
<style>
body, h1, h2, h3, h4, h5, h6, p, span, a, li, button, input, label, textarea, select {{
   font-family: 'Sora', sans-serif !important;
   letter-spacing: -0.015em;
}}
.nested-services-menu {{ padding: 10px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 280px; background: #ffffff; list-style: none; margin: 0; }}
.dropdown-submenu {{ position: relative; padding: 2px 0; }}
.dropdown-submenu > .dropdown-menu {{ top: 0; left: 100%; margin-top: -5px; display: none; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 260px; background: #ffffff; padding: 10px; }}
.dropdown-submenu:hover > .dropdown-menu {{ display: block; }}
.nested-item {{ padding: 10px 15px !important; font-weight: 500 !important; font-size: 15px !important; color: #374151 !important; border-radius: 6px; transition: all 0.2s; display: flex !important; justify-content: space-between !important; align-items: center !important; }}
.nested-item:hover {{ background-color: #f9fafb !important; color: #000000 !important; }}
.nested-subitem {{ padding: 8px 15px !important; font-weight: 500 !important; font-size: 14px !important; color: #4b5563 !important; border-radius: 6px; transition: all 0.2s; display: flex !important; align-items: center !important; }}
.nested-subitem:hover {{ background-color: #f9fafb !important; color: #FF2E3E !important; }}
@media (max-width: 991px) {{ .dropdown-submenu > .dropdown-menu {{ display: block; position: static; box-shadow: none; border: none; padding-left: 20px; margin-top: 5px; background: transparent; }} .nested-item i.fa-angle-right {{ display: none; }} }}
</style>
</head>"""

def nav(prefix=""):
    """Generate full nav with correct path prefix."""
    p = prefix
    return f"""   <!-- NAVIGATION -->
   <nav id="navigration" class="navbar fixed-top p-0">
      <div class="container">
         <a class="logo d-flex align-items-center" href="{p}index.html" style="text-decoration: none;"><img src="{p}img/logo.png" alt="Techtox Logo" style="height: 36px; width: auto;"></a>
         <div class="sidenav">
            <div class="header">
               <a class="logo d-lg-none d-flex align-items-center" href="{p}index.html" style="text-decoration: none;"><img src="{p}img/logo.png" alt="Techtox Logo" style="height: 36px; width: auto;"></a>
               <a href="#" class="d-lg-none" id="showsidenav"><i class="fa fa-times" style="font-size: 28px; color: #ffffff; cursor: pointer;"></i></a>
            </div>
             <ul class="mb-0 position-relative d-lg-flex align-items-center" id="main-nav-list">
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#companyDropdown" aria-expanded="false" aria-haspopup="true">Company <i class="fa fa-angle-down"></i></a>
                   <div id="companyDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 240px; background: #ffffff;">
                       <a class="dropdown-item" href="{p}about.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-info-circle" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> About Techtox</a>
                       <a class="dropdown-item" href="{p}process.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-project-diagram" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> How We Work</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#servicesDropdown" aria-expanded="false" aria-haspopup="true">Services <i class="fa fa-angle-down"></i></a>
                   <div id="servicesDropdown" class="dropdown-menus collapse" style="padding:0; border:none; box-shadow:none; background:transparent;">
                      <ul class="nested-services-menu">
                          <li class="dropdown-submenu">
                              <a class="dropdown-item nested-item" href="#"><span><i class="fa fa-code" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Development</span><i class="fa fa-angle-right" style="color: #9ca3af;"></i></a>
                              <ul class="dropdown-menu">
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/web-applications.html"><i class="fal fa-globe" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Web Applications</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/api-software-integration.html"><i class="fal fa-plug" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> API &amp; Integrations</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/wordpress-solutions.html"><i class="fab fa-wordpress" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> WordPress Solutions</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/shopify-stores.html"><i class="fab fa-shopify" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Shopify Stores</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/desktop-applications.html"><i class="fal fa-desktop" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Desktop Apps</a></li>
                              </ul>
                          </li>
                          <li class="dropdown-submenu">
                              <a class="dropdown-item nested-item" href="#"><span><i class="fal fa-robot" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Automation</span><i class="fa fa-angle-right" style="color: #9ca3af;"></i></a>
                              <ul class="dropdown-menu">
                                   <li><a class="dropdown-item nested-subitem" href="{p}services/lead-crm-automation.html"><i class="fal fa-filter" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Lead &amp; CRM Automation</a></li>
                                   <li><a class="dropdown-item nested-subitem" href="{p}services/appointment-follow-up-automation.html"><i class="fal fa-calendar-check" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Appointment &amp; Follow-up</a></li>
                                   <li><a class="dropdown-item nested-subitem" href="{p}services/ai-customer-support.html"><i class="fal fa-headset" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> AI Customer Support</a></li>
                                   <li><a class="dropdown-item nested-subitem" href="{p}services/custom-dashboards.html"><i class="fal fa-chart-pie" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Reporting &amp; Dashboards</a></li>
                                   <li><a class="dropdown-item nested-subitem" href="{p}services/workflow-automation.html"><i class="fal fa-cogs" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Workflow Automation</a></li>
                                   <li><a class="dropdown-item nested-subitem" href="{p}services/ai-voice-workflow-agents.html"><i class="fal fa-robot" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Voice &amp; Workflow Agents</a></li>
                              </ul>
                          </li>
                          <li class="dropdown-submenu">
                              <a class="dropdown-item nested-item" href="#"><span><i class="fa fa-paint-brush" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Creative</span><i class="fa fa-angle-right" style="color: #9ca3af;"></i></a>
                              <ul class="dropdown-menu">
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/ui-ux-design.html"><i class="fa fa-mobile-alt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> UI/UX Design</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/graphic-design.html"><i class="fa fa-pen-nib" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Graphic Design</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/video-editing.html"><i class="fa fa-video" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Video Editing</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/social-media-design.html"><i class="fa fa-share-alt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Social Media Design</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/3d-vfx.html"><i class="fa fa-cube" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> 3D &amp; VFX</a></li>
                              </ul>
                          </li>
                          <li class="dropdown-submenu">
                              <a class="dropdown-item nested-item" href="#"><span><i class="fa fa-bullhorn" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Marketing</span><i class="fa fa-angle-right" style="color: #9ca3af;"></i></a>
                              <ul class="dropdown-menu">
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/linkedin-growth.html"><i class="fab fa-linkedin" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> LinkedIn Growth</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/digital-marketing.html"><i class="fa fa-ad" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Digital Marketing</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/email-marketing.html"><i class="fa fa-envelope-open-text" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Email Marketing</a></li>
                                  <li><a class="dropdown-item nested-subitem" href="{p}services/freelancing-platform-management.html"><i class="fa fa-briefcase" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Platform Management</a></li>
                              </ul>
                          </li>
                          <li><hr class="dropdown-divider" style="margin: 8px 0; border-top: 1px solid #e5e7eb;"></li>
                          <li><a class="dropdown-item nested-item" href="{p}services.html" style="color: #FF2E3E !important; font-weight: 600 !important; justify-content: flex-start !important;"><i class="fa fa-arrow-right" style="width:20px; margin-right:8px;"></i> Explore All Services</a></li>
                      </ul>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#solutionsDropdown" aria-expanded="false" aria-haspopup="true">Solutions <i class="fa fa-angle-down"></i></a>
                   <div id="solutionsDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 290px; background: #ffffff;">
                       <a class="dropdown-item" href="{p}solutions/speed-to-lead.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-bolt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Speed-to-Lead Engine</a>
                       <a class="dropdown-item" href="{p}solutions/automate-business-processes.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-cogs" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Automate Processes</a>
                       <a class="dropdown-item" href="{p}solutions/crm-integration.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-sync" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> CRM Integration</a>
                       <a class="dropdown-item" href="{p}solutions/build-a-website.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-laptop-code" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Build a Website</a>
                       <a class="dropdown-item" href="{p}solutions/launch-ecommerce.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-shopping-bag" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Launch E-Commerce</a>
                       <a class="dropdown-item" href="{p}solutions/ai-powered-business.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-brain" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Add AI Capabilities</a>
                       <hr class="dropdown-divider" style="margin: 8px 0; border-top: 1px solid #e5e7eb;">
                       <a class="dropdown-item" href="{p}solutions/index.html" style="padding: 10px; font-weight: 600; font-size: 14px; color: #FF2E3E;"><i class="fa fa-arrow-right" style="width:20px; margin-right:8px; display:inline-block; text-align:center;"></i> View All Solutions</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#industriesDropdown" aria-expanded="false" aria-haspopup="true">Industries <i class="fa fa-angle-down"></i></a>
                   <div id="industriesDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 260px; background: #ffffff;">
                       <a class="dropdown-item" href="{p}industries/real-estate.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-building" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Real Estate</a>
                       <a class="dropdown-item" href="{p}industries/b2b-saas.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-cloud" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> B2B SaaS</a>
                       <a class="dropdown-item" href="{p}industries/ecommerce.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-shopping-cart" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> E-Commerce</a>
                       <a class="dropdown-item" href="{p}industries/legal.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-balance-scale" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Legal Practices</a>
                       <a class="dropdown-item" href="{p}industries/healthcare.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-heartbeat" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Healthcare</a>
                       <a class="dropdown-item" href="{p}industries/financial.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-chart-line" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Financial Services</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#academyDropdown" aria-expanded="false" aria-haspopup="true">Academy <i class="fa fa-angle-down"></i></a>
                   <div id="academyDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 270px; background: #ffffff;">
                       <a class="dropdown-item" href="{p}academy/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-graduation-cap" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Academy Hub</a>
                       <a class="dropdown-item" href="{p}academy/courses/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-book-open" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Courses</a>
                       <a class="dropdown-item" href="{p}academy/internship/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-briefcase" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Paid Internship</a>
                       <a class="dropdown-item" href="{p}academy/how-it-works.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-route" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> How It Works</a>
                       <a class="dropdown-item" href="{p}academy/why.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-shield-alt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Why Techtox Academy</a>
                       <a class="dropdown-item" href="{p}academy/faq.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-question-circle" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Academy FAQ</a>
                       <hr class="dropdown-divider" style="margin: 8px 0; border-top: 1px solid #e5e7eb;">
                       <a class="dropdown-item" href="{p}academy/apply.html" style="padding: 10px; font-weight: 600; font-size: 14px; color: #FF2E3E;"><i class="fa fa-arrow-right" style="width:20px; margin-right:8px; display:inline-block; text-align:center;"></i> Apply Now</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#resourcesDropdown" aria-expanded="false" aria-haspopup="true">Resources <i class="fa fa-angle-down"></i></a>
                   <div id="resourcesDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 230px; background: #ffffff;">
                       <a class="dropdown-item" href="{p}resources/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-folder-open" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Resources Hub</a>
                       <a class="dropdown-item" href="{p}blog/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-newspaper" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Blog</a>
                       <a class="dropdown-item" href="{p}faq.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-question" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> FAQ</a>
                   </div>
                </li>
                <li class="nav-item"><a class="nav-link" href="{p}contact.html">Contact Us</a></li>
             </ul>
         </div>
         <a href="{p}contact.html" class="fv-nav-circle d-none d-md-flex" aria-label="Let's Connect">
            <i class="fa fa-arrow-right arrow-main"></i>
            <i class="fa fa-arrow-right arrow-hover"></i>
         </a>
         <div id="hamburger" class="d-lg-none"><i class="fa fa-bars" style="font-size: 28px; color: #ffffff; cursor: pointer;"></i></div>
      </div>
   </nav>"""

def footer(prefix=""):
    p = prefix
    return f"""   <!-- FOOTER -->
   <footer id="footerSection" style="padding-bottom: 40px !important;"><div class="container"><div class="row">
      <div class="col-lg-3 mb-5 mb-lg-0">
         <a class="logo d-flex align-items-center" href="{p}index.html">
            <img src="{p}img/logo-dark.png" alt="Techtox Logo" style="height:40px; width: auto; margin-right:12px;">
         </a>
         <p class="about">Operational automation, custom software, and digital systems engineered from Islamabad for global operators.</p>
         <div class="social-links">
            <a href="https://wa.me/923425034517" target="_blank" rel="noopener" aria-label="WhatsApp"><i class="fab fa-whatsapp"></i></a>
            <a href="https://www.linkedin.com/company/Techtox" target="_blank" rel="noopener" aria-label="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
            <a href="mailto:contact@techtox.co" aria-label="Email"><i class="fa fa-envelope"></i></a>
         </div>
      </div>
      <div class="col-6 col-lg-2 mb-4 mb-lg-0"><div class="footer-box"><p class="title">Company</p><a href="{p}about.html">About</a><a href="{p}process.html">How We Work</a><a href="{p}services.html">All Services</a><a href="{p}industries/real-estate.html">Real Estate</a></div></div>
      <div class="col-6 col-lg-2 mb-4 mb-lg-0"><div class="footer-box"><p class="title">Solutions</p><a href="{p}solutions/speed-to-lead.html">Speed-to-Lead</a><a href="{p}solutions/automate-business-processes.html">Automation</a><a href="{p}solutions/crm-integration.html">CRM Sync</a><a href="{p}solutions/build-a-website.html">Websites</a></div></div>
      <div class="col-6 col-lg-2 mb-4 mb-lg-0"><div class="footer-box"><p class="title">Academy</p><a href="{p}academy/index.html">Academy Hub</a><a href="{p}academy/courses/index.html">Courses</a><a href="{p}academy/internship/index.html">Internship</a><a href="{p}academy/apply.html">Apply Now</a></div></div>
      <div class="col-6 col-lg-3"><div class="footer-box"><p class="title">Resources</p><a href="{p}blog/index.html">Blog</a><a href="{p}faq.html">FAQ</a><a href="mailto:contact@techtox.co">contact@techtox.co</a><a href="https://wa.me/923425034517" target="_blank" rel="noopener">+92 342 5034517 (WhatsApp)</a><a href="{p}contact.html">Islamabad, Pakistan</a></div></div>
   </div><div class="row mt-5 pt-4 footer-bottom"><div class="col-md-6"><p>&copy; 2026 Techtox. All rights reserved.</p></div><div class="col-md-6 text-md-right"><a href="{p}terms.html" class="mr-4">Terms and Conditions</a><a href="{p}privacy.html">Privacy Policy</a></div></div></div>
   </footer>"""

def scripts(prefix=""):
    p = prefix
    return f"""   <div id="portfolio" aria-hidden="true" style="display:none;"></div>
   <script src="{p}js/jquery.min.js"></script>
   <script src="{p}js/bootstrap.min.js"></script>
   <script src="{p}js/popper.min.js"></script>
   <script src="{p}js/font-awesome-pro.js"></script>
   <script src="{p}js/wow.min.js"></script>
   <script src="{p}js/mixitup.min.js"></script>
   <script src="{p}js/jquery.magnific-popup.min.js"></script>
   <script src="{p}js/jquery.counterup.min.js"></script>
   <script src="{p}js/jquery.waypoints.min.js"></script>
   <script src="{p}js/owl.carousel.min.js"></script>
   <script src="{p}js/custom.js"></script>
   <script src="{p}js/chatbot.js"></script>
</body>
</html>"""

def hero(eyebrow, h1, lead, prefix=""):
    return f"""   <!-- HERO -->
   <section class="fv-page-hero" style="padding: 160px 0 80px; background: #000; position: relative; overflow: hidden;">
      <div style="position:absolute;top:0;left:0;right:0;bottom:0;background-image:radial-gradient(circle at 1px 1px, rgba(255,255,255,0.03) 1px, transparent 0);background-size:40px 40px;"></div>
      <div class="container" style="position:relative;">
         <div class="row justify-content-center text-center">
            <div class="col-lg-8">
               <span class="wow fadeInUp" data-wow-delay="0.1s" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:20px;">{eyebrow}</span>
               <h1 class="wow fadeInUp" data-wow-delay="0.2s" style="font-family:'Sora',sans-serif;font-size:52px;font-weight:600;letter-spacing:-2px;color:#ffffff;line-height:1.1;margin-bottom:24px;">{h1}</h1>
               <p class="wow fadeInUp" data-wow-delay="0.3s" style="font-size:17px;color:rgba(255,255,255,0.65);line-height:1.7;max-width:600px;margin:0 auto 36px;">{lead}</p>
               <div class="wow fadeInUp" data-wow-delay="0.4s">
                  <a href="{prefix}contact.html" class="fv-dual-btn">
                     <span class="fv-btn-pill">START YOUR PROJECT</span>
                     <div class="fv-btn-circle"><i class="fa fa-arrow-right arrow-main"></i><i class="fa fa-arrow-right arrow-hover"></i></div>
                  </a>
               </div>
            </div>
         </div>
      </div>
   </section>"""

def breadcrumb(items, prefix=""):
    crumbs = ""
    for i, (label, href) in enumerate(items):
        if href:
            crumbs += f'<li class="breadcrumb-item"><a href="{prefix}{href}" style="color:#FF2E3E;">{label}</a></li>'
        else:
            crumbs += f'<li class="breadcrumb-item active" style="color:#6b7280;">{label}</li>'
    return f"""   <nav aria-label="breadcrumb" style="padding: 12px 0; border-bottom: 1px solid #f3f4f6; background:#fff;">
      <div class="container">
         <ol class="breadcrumb" style="margin:0; background:transparent; padding:0; font-family:'Sora',sans-serif; font-size:13px;">
            {crumbs}
         </ol>
      </div>
   </nav>"""

def cta_split(prefix=""):
    p = prefix
    return f"""   <!-- CLOSING CTA (SPLIT) -->
   <section class="fv-cta-split py-5" id="contactArea" style="position: relative; overflow: hidden;">
      <img src="{p}img/cta_bg_2.webp" alt="Abstract Background" loading="lazy" class="wow fadeIn" data-wow-duration="1.5s" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 0;">
      <div style="position:absolute; inset:0; background: linear-gradient(90deg, rgba(17,24,39,0.95) 0%, rgba(17,24,39,0.7) 100%); z-index:0;"></div>
      <div class="container" style="position:relative; z-index:1; padding-top: 100px; padding-bottom: 100px;">
         <div class="row align-items-center">
            <div class="col-lg-6 mb-5 mb-lg-0 pr-lg-5 wow fadeInLeft" data-wow-delay="0.1s">
               <h2 class="fw-bold mb-4" style="color: #ffffff; font-family: 'Sora', sans-serif; font-size: 56px; line-height: 1.1; letter-spacing: -1px;">
                  Ready to automate and scale?
               </h2>
               <p style="color: #d1d5db; font-family: 'Sora', sans-serif; font-size: 18px; line-height: 1.6; max-width: 500px; margin-bottom: 40px;">
                  Tell us what is slowing your team down. We will help you identify where development, automation, or creative marketing can drive the biggest ROI for your business.
               </p>
               <a href="{p}contact.html" class="fv-dual-btn">
                  <span class="fv-btn-pill">START YOUR PROJECT</span>
                  <div class="fv-btn-circle">
                     <i class="fa fa-arrow-right arrow-main"></i>
                     <i class="fa fa-arrow-right arrow-hover"></i>
                  </div>
               </a>
            </div>
            <div class="col-lg-5 offset-lg-1 wow fadeInRight" data-wow-delay="0.2s">
               <ul class="cta-check-list list-unstyled m-0">
                  <li class="d-flex align-items-center mb-4 pb-2">
                     <i class="fa fa-check text-white mr-4" style="font-size: 22px;"></i>
                     <span style="color: #ffffff; font-family: 'Sora', sans-serif; font-size: 20px; font-weight: 500;">Custom AI Agents</span>
                  </li>
                  <li class="d-flex align-items-center mb-4 pb-2">
                     <i class="fa fa-check text-white mr-4" style="font-size: 22px;"></i>
                     <span style="color: #ffffff; font-family: 'Sora', sans-serif; font-size: 20px; font-weight: 500;">Business-first Architecture</span>
                  </li>
                  <li class="d-flex align-items-center mb-4 pb-2">
                     <i class="fa fa-check text-white mr-4" style="font-size: 22px;"></i>
                     <span style="color: #ffffff; font-family: 'Sora', sans-serif; font-size: 20px; font-weight: 500;">Seamless Integrations</span>
                  </li>
                  <li class="d-flex align-items-center mb-4 pb-2">
                     <i class="fa fa-check text-white mr-4" style="font-size: 22px;"></i>
                     <span style="color: #ffffff; font-family: 'Sora', sans-serif; font-size: 20px; font-weight: 500;">Enterprise-grade Security</span>
                  </li>
                  <li class="d-flex align-items-center">
                     <i class="fa fa-check text-white mr-4" style="font-size: 22px;"></i>
                     <span style="color: #ffffff; font-family: 'Sora', sans-serif; font-size: 20px; font-weight: 500;">Ongoing Support</span>
                  </li>
               </ul>
            </div>
         </div>
      </div>
   </section>"""

def chatbot():
    return """   <!-- CHATBOT -->
   <div id="chatbot-container"></div>"""

# ============================================================
# PAGE: process.html (root level)
# ============================================================

def build_process():
    p = ""
    content = head("How We Work | Techtox", "Our 6-step delivery process: discovery, architecture, build, test, launch, optimise. No black boxes — you see every step.", p)
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += hero("HOW WE WORK", "From bottleneck to better system.", "We follow a proven 6-step delivery process built for reliability. No sprints that vanish into silence — just clear milestones, honest updates, and systems that hold.", p)
    
    # Steps section
    content += """
   <!-- PROCESS STEPS -->
   <section style="background:#ffffff; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center mb-60">
            <div class="col-lg-7 text-center">
               <span class="wow fadeInUp" data-wow-delay="0.1s" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">THE PROCESS</span>
               <h2 class="wow fadeInUp" data-wow-delay="0.2s" style="font-family:'Sora',sans-serif;font-size:42px;font-weight:600;letter-spacing:-1.5px;color:#000;line-height:1.1;margin-bottom:16px;">Six steps. Zero ambiguity.</h2>
               <p class="wow fadeInUp" data-wow-delay="0.3s" style="font-size:16px;color:#6b7280;line-height:1.7;">Every engagement follows this sequence so you always know exactly where your project stands.</p>
            </div>
         </div>
"""
    steps = [
        ("01", "fa-search", "Discovery Call", "We spend 30 minutes mapping your current workflow: where leads drop, where data gets lost, what your team hates doing manually. No pitch deck — just diagnosis."),
        ("02", "fa-drafting-compass", "Architecture Blueprint", "We design the full system on paper first. Data flows, webhook endpoints, CRM field maps, automation triggers. You approve the blueprint before a single line of code is written."),
        ("03", "fa-code", "Build & Configure", "Our engineers build in sprints of 5–7 days. You get a staging link after each sprint. Automation is configured in Make.com / n8n, code is written in clean, documented modules."),
        ("04", "fa-vial", "Quality Assurance", "Every webhook is stress-tested with synthetic load. Every CRM sync is verified with real test contacts. We document every edge case before you see the system."),
        ("05", "fa-rocket", "Launch & Handover", "We deploy to production, configure monitoring alerts, and run a live walkthrough with your team. Full documentation and Loom videos are delivered so your team can operate independently."),
        ("06", "fa-chart-line", "Optimise & Retain", "After 30 days live, we review performance metrics with you: response latency, lead capture rates, sync errors. Retainer clients get ongoing optimisations monthly."),
    ]
    for step_num, icon, title, desc in steps:
        delay = str(0.1 + steps.index((step_num, icon, title, desc)) * 0.1) + "s"
        content += f"""
         <div class="row align-items-start mb-5 wow fadeInUp" data-wow-delay="{delay}">
            <div class="col-lg-1 text-center mb-3 mb-lg-0">
               <div class="process-number" style="width:60px;height:60px;border-radius:50%;background:#000;display:flex;align-items:center;justify-content:center;margin:0 auto;">
                  <span style="font-family:'Sora',sans-serif;font-size:18px;font-weight:700;color:#FF2E3E;">{step_num}</span>
               </div>
            </div>
            <div class="col-lg-11">
               <div style="border-left:2px solid #f3f4f6;padding-left:32px;padding-bottom:48px;">
                  <i class="fa {icon}" style="font-size:20px;color:#FF2E3E;margin-bottom:12px;display:block;"></i>
                  <h3 style="font-family:'Sora',sans-serif;font-size:22px;font-weight:600;color:#000;letter-spacing:-0.5px;margin-bottom:12px;">{title}</h3>
                  <p style="font-size:15px;color:#6b7280;line-height:1.7;max-width:680px;">{desc}</p>
               </div>
            </div>
         </div>"""
    
    content += """
      </div>
   </section>"""
    
    # What you get section
    content += """
   <!-- WHAT YOU GET -->
   <section style="background:#f9fafb; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center mb-5">
            <div class="col-lg-7 text-center">
               <h2 class="wow fadeInUp" style="font-family:'Sora',sans-serif;font-size:36px;font-weight:600;letter-spacing:-1px;color:#000;margin-bottom:16px;">What you get at every stage</h2>
            </div>
         </div>
         <div class="row">
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.1s">
               <div class="feature-light-card" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;height:100%;">
                  <div class="fl-icon" style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa fa-comments"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">Weekly Slack Updates</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">A brief written update every Friday covering what was built, what's next, and any blockers. No surprises.</p>
               </div>
            </div>
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.2s">
               <div class="feature-light-card" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;height:100%;">
                  <div class="fl-icon" style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa fa-file-alt"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">Full Documentation</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">Every automation is documented with field maps, trigger conditions, and error handling notes. Your team can operate it without us.</p>
               </div>
            </div>
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="0.3s">
               <div class="feature-light-card" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;height:100%;">
                  <div class="fl-icon" style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa fa-video"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">Loom Walkthroughs</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">Screen-recorded walkthroughs of every system delivered so your team can reference them any time.</p>
               </div>
            </div>
         </div>
      </div>
   </section>"""
    
    content += "\n" + cta_split(p)
    content += "\n" + chatbot()
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

# ============================================================
# PAGE BUILDER: solution page
# ============================================================

def build_solution_page(slug, title, eyebrow, h1, lead, problem_cards, workflow_steps, features, services_links, prefix="../"):
    p = prefix
    content = head(f"{title} | Techtox Solutions", lead, p)
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += breadcrumb([("Home", "index.html"), ("Solutions", "solutions/index.html"), (title, None)], p)
    content += hero(eyebrow, h1, lead, p)
    
    # Problem cards
    content += f"""
   <!-- PROBLEM CARDS -->
   <section style="background:#ffffff; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center mb-5">
            <div class="col-lg-7 text-center">
               <span class="wow fadeInUp" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">THE PROBLEM</span>
               <h2 class="wow fadeInUp" data-wow-delay="0.1s" style="font-family:'Sora',sans-serif;font-size:36px;font-weight:600;letter-spacing:-1px;color:#000;line-height:1.1;margin-bottom:16px;">What's holding your business back</h2>
            </div>
         </div>
         <div class="row">"""
    for i, (icon, prob_title, prob_desc) in enumerate(problem_cards):
        delay = f"0.{i+1}s"
        content += f"""
            <div class="col-md-4 mb-4 wow fadeInUp" data-wow-delay="{delay}">
               <div class="problem-card" style="background:#fff;border:1px solid #fee2e2;border-radius:12px;padding:28px;height:100%;transition:transform 0.3s;" onmouseover="this.style.transform='translateY(-4px)'" onmouseout="this.style.transform='translateY(0)'">
                  <div style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa {icon}"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">{prob_title}</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">{prob_desc}</p>
               </div>
            </div>"""
    content += """
         </div>
      </div>
   </section>"""
    
    # Workflow steps (dark)
    content += f"""
   <!-- HOW WE SOLVE IT -->
   <section class="shadcn-dark-grid" style="background:#0a0a0a; padding: 80px 0; position:relative; overflow:hidden;">
      <div style="position:absolute;top:0;left:0;right:0;bottom:0;background-image:radial-gradient(circle at 1px 1px,rgba(255,255,255,0.03) 1px,transparent 0);background-size:40px 40px;"></div>
      <div class="container" style="position:relative;">
         <div class="row justify-content-center mb-5">
            <div class="col-lg-7 text-center">
               <span class="wow fadeInUp" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">THE SOLUTION</span>
               <h2 class="wow fadeInUp" data-wow-delay="0.1s" style="font-family:'Sora',sans-serif;font-size:36px;font-weight:600;letter-spacing:-1px;color:#ffffff;line-height:1.1;margin-bottom:16px;">How Techtox engineers the fix</h2>
            </div>
         </div>
         <div class="row">"""
    for i, (step_n, icon, step_title, step_desc) in enumerate(workflow_steps):
        delay = f"0.{i+1}s"
        content += f"""
            <div class="col-md-6 col-lg-4 mb-4 wow fadeInUp" data-wow-delay="{delay}">
               <div class="workflow-step-card" style="background:#111;border:1px solid rgba(255,255,255,0.08);border-radius:12px;padding:28px;height:100%;">
                  <div style="display:flex;align-items:center;margin-bottom:16px;">
                     <span style="font-family:'Sora',sans-serif;font-size:32px;font-weight:700;color:#FF2E3E;margin-right:12px;line-height:1;">{step_n}</span>
                     <i class="fa {icon}" style="font-size:18px;color:rgba(255,255,255,0.4);"></i>
                  </div>
                  <h4 style="font-size:16px;font-weight:600;color:#fff;margin-bottom:10px;">{step_title}</h4>
                  <p style="font-size:14px;color:rgba(255,255,255,0.5);line-height:1.6;">{step_desc}</p>
               </div>
            </div>"""
    content += """
         </div>
      </div>
   </section>"""
    
    # Feature cards (what's included)
    content += f"""
   <!-- WHAT'S INCLUDED -->
   <section style="background:#f9fafb; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center mb-5">
            <div class="col-lg-7 text-center">
               <span class="wow fadeInUp" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">WHAT'S INCLUDED</span>
               <h2 class="wow fadeInUp" data-wow-delay="0.1s" style="font-family:'Sora',sans-serif;font-size:36px;font-weight:600;letter-spacing:-1px;color:#000;line-height:1.1;">Everything in the engagement</h2>
            </div>
         </div>
         <div class="row">"""
    for i, (icon, feat_title, feat_desc) in enumerate(features):
        delay = f"0.{(i%3)+1}s"
        content += f"""
            <div class="col-md-6 col-lg-4 mb-4 wow fadeInUp" data-wow-delay="{delay}">
               <div class="feature-light-card" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:28px;height:100%;transition:transform 0.3s;" onmouseover="this.style.transform='translateY(-4px)'" onmouseout="this.style.transform='translateY(0)'">
                  <div class="fl-icon" style="font-size:24px;color:#FF2E3E;margin-bottom:16px;"><i class="fa {icon}"></i></div>
                  <h4 style="font-size:17px;font-weight:600;color:#000;margin-bottom:10px;">{feat_title}</h4>
                  <p style="font-size:14px;color:#6b7280;line-height:1.6;">{feat_desc}</p>
               </div>
            </div>"""
    content += """
         </div>
      </div>
   </section>"""
    
    # Related services
    if services_links:
        content += f"""
   <!-- RELATED SERVICES -->
   <section style="background:#fff; padding: 60px 0;">
      <div class="container text-center">
         <span class="wow fadeInUp" style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:16px;">RELATED SERVICES</span>
         <h3 class="wow fadeInUp" data-wow-delay="0.1s" style="font-family:'Sora',sans-serif;font-size:26px;font-weight:600;color:#000;margin-bottom:32px;">Specific services that power this solution</h3>
         <div class="d-flex flex-wrap justify-content-center gap-3">"""
        for svc_label, svc_href in services_links:
            content += f'<a href="{p}{svc_href}" style="display:inline-block;padding:10px 22px;border:1px solid #e5e7eb;border-radius:6px;font-size:14px;font-weight:500;color:#374151;text-decoration:none;transition:all 0.2s;" onmouseover="this.style.borderColor=\'#FF2E3E\';this.style.color=\'#FF2E3E\'" onmouseout="this.style.borderColor=\'#e5e7eb\';this.style.color=\'#374151\'">{svc_label}</a>'
        content += """
         </div>
      </div>
   </section>"""
    
    content += "\n" + cta_split(p)
    content += "\n" + chatbot()
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

# ============================================================
# PAGE BUILDER: hub page (solutions/index, academy/index, etc.)
# ============================================================

def build_hub_page(title, desc, eyebrow, h1, lead, cards, prefix="../", extra_sections=""):
    p = prefix
    content = head(title, desc, p)
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += hero(eyebrow, h1, lead, p)
    
    content += f"""
   <!-- CARDS HUB -->
   <section style="background:#ffffff; padding: 80px 0;">
      <div class="container">
         <div class="row">"""
    for i, (icon, card_title, card_desc, card_href) in enumerate(cards):
        delay = f"0.{(i%4)+1}s"
        link = f"{p}{card_href}" if card_href else "#"
        content += f"""
            <div class="col-md-6 col-lg-4 mb-4 wow fadeInUp" data-wow-delay="{delay}">
               <a href="{link}" style="text-decoration:none;display:block;height:100%;">
                  <div class="feature-light-card" style="background:#f9fafb;border:1px solid #e5e7eb;border-radius:12px;padding:32px;height:100%;transition:all 0.3s;" onmouseover="this.style.borderColor='#FF2E3E';this.style.transform='translateY(-4px)'" onmouseout="this.style.borderColor='#e5e7eb';this.style.transform='translateY(0)'">
                     <div class="fl-icon" style="font-size:28px;color:#FF2E3E;margin-bottom:20px;"><i class="fa {icon}"></i></div>
                     <h3 style="font-size:19px;font-weight:600;color:#000;margin-bottom:12px;">{card_title}</h3>
                     <p style="font-size:14px;color:#6b7280;line-height:1.6;margin-bottom:16px;">{card_desc}</p>
                     <span style="font-size:13px;font-weight:600;color:#FF2E3E;">Learn more <i class="fa fa-arrow-right" style="font-size:11px;"></i></span>
                  </div>
               </a>
            </div>"""
    content += """
         </div>
      </div>
   </section>"""
    
    if extra_sections:
        content += extra_sections
    
    content += "\n" + cta_split(p)
    content += "\n" + chatbot()
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

# ============================================================
# BUILD ALL PAGES
# ============================================================

pages_to_write = {}

# ── process.html ───────────────────────────────────────────
pages_to_write["process.html"] = build_process()

# ── solutions/index.html ──────────────────────────────────
pages_to_write["solutions/index.html"] = build_hub_page(
    "Solutions | Techtox",
    "Six outcome-focused solutions for real estate, SaaS, and e-commerce operators. Speed-to-lead, CRM integration, automation, websites, and AI.",
    "SOLUTIONS",
    "Pick the outcome you need.",
    "We don't sell technology — we sell outcomes. Choose the system your business needs right now.",
    [
        ("fa-bolt", "Speed-to-Lead Engine", "Route every property inquiry to your CRM and sales rep within 60 seconds of capture.", "solutions/speed-to-lead.html"),
        ("fa-cogs", "Automate Business Processes", "Replace repetitive manual workflows with multi-step automations that run 24/7.", "solutions/automate-business-processes.html"),
        ("fa-sync", "CRM Integration", "Connect your forms, portals, and ads directly to Follow Up Boss, HubSpot, GoHighLevel, or Salesforce.", "solutions/crm-integration.html"),
        ("fa-laptop-code", "Build a Website", "Professional, fast-loading websites engineered for conversion — not just aesthetics.", "solutions/build-a-website.html"),
        ("fa-shopping-bag", "Launch E-Commerce", "Shopify stores with product automation, inventory sync, and customer lifecycle flows.", "solutions/launch-ecommerce.html"),
        ("fa-brain", "Add AI Capabilities", "Layer AI agents, voice bots, or intelligent decision trees onto your existing stack.", "solutions/ai-powered-business.html"),
    ]
)

# ── solutions/speed-to-lead.html ─────────────────────────
pages_to_write["solutions/speed-to-lead.html"] = build_solution_page(
    slug="speed-to-lead",
    title="Speed-to-Lead Engine",
    eyebrow="SOLUTIONS / SPEED-TO-LEAD",
    h1="Respond to every inquiry in under 60 seconds.",
    lead="78% of buyers choose the company that responds first. We build webhook pipelines that capture leads from any source and alert your team instantly.",
    problem_cards=[
        ("fa-clock", "Leads Sit in Inboxes", "Sales reps manually check email every few hours. By the time they respond, the prospect has called a competitor."),
        ("fa-random", "Fragmented Sources", "Leads arrive from Meta Ads, Google, your website, Rightmove, and Zillow — with no unified intake pipeline."),
        ("fa-cut", "CRM Data Loss", "Without automated field mapping, critical data (UTM source, campaign, ad set) disappears before it reaches your CRM."),
    ],
    workflow_steps=[
        ("01", "fa-filter", "Universal Webhook Ingestion", "Every source (Meta, Google, website forms, portals) posts to a single webhook endpoint. No lead is missed."),
        ("02", "fa-broom", "Data Hygiene & Dedup", "Phone numbers are normalised, emails validated, and duplicates merged before the contact is created in your CRM."),
        ("03", "fa-users-cog", "Intelligent Routing", "Leads are assigned using round-robin, territory rules, or agent availability logic."),
        ("04", "fa-mobile-alt", "Sub-60s Alert", "Your rep receives a rich lead card on WhatsApp/Slack with name, phone, source, budget, and property type."),
        ("05", "fa-calendar-check", "Auto Follow-Up Sequence", "SMS, email, and WhatsApp messages fire at 0, 5, and 60-minute intervals if the rep hasn't called."),
        ("06", "fa-chart-bar", "Attribution Tracking", "UTM parameters are preserved through the full funnel so you know which campaigns generate closed deals."),
    ],
    features=[
        ("fa-plug", "Multi-Source Webhook Capture", "Meta Ads, Google Ads, website forms, Rightmove, Zillow, Zoopla — all connected."),
        ("fa-database", "CRM Sync", "Follow Up Boss, kvCORE, GoHighLevel, HubSpot, Salesforce — your CRM, our integration."),
        ("fa-bell", "Instant Rep Alerts", "Rich lead cards delivered via WhatsApp, Slack, SMS, or email within 60 seconds."),
        ("fa-envelope-open-text", "Automated Follow-up", "Multi-channel follow-up sequences with configurable timing and templates."),
        ("fa-fingerprint", "Deduplication Engine", "Prevents double contacts from multiple campaign channels."),
        ("fa-shield-alt", "Fallback Queue", "If the primary rep doesn't respond in 5 minutes, the lead is escalated to backup."),
    ],
    services_links=[
        ("Lead & CRM Automation", "services/lead-crm-automation.html"),
        ("Appointment & Follow-up", "services/appointment-follow-up-automation.html"),
        ("Workflow Automation", "services/workflow-automation.html"),
    ]
)

# ── solutions/automate-business-processes.html ───────────
pages_to_write["solutions/automate-business-processes.html"] = build_solution_page(
    slug="automate-business-processes",
    title="Automate Business Processes",
    eyebrow="SOLUTIONS / AUTOMATION",
    h1="Stop doing manually what a machine can do better.",
    lead="Repetitive workflows drain your team's time and introduce errors. We engineer multi-step automations that run 24/7 without supervision.",
    problem_cards=[
        ("fa-copy", "Copy-Paste Data Entry", "Teams spend hours copying data between CRM, spreadsheets, invoicing tools, and email — introducing errors at every step."),
        ("fa-clock", "Delayed Internal Processes", "Approval workflows, task creation, and status updates depend on someone remembering to do them."),
        ("fa-exclamation-triangle", "Human Error", "Manual processes fail under volume. A single missed step can mean a lost client or a compliance issue."),
    ],
    workflow_steps=[
        ("01", "fa-map", "Process Mapping", "We document your current workflow end-to-end, identifying every manual touchpoint that can be automated."),
        ("02", "fa-sitemap", "Trigger Architecture", "Define the events that kick off each automation: form submit, CRM stage change, payment received, date/time."),
        ("03", "fa-code-branch", "Multi-Step Logic", "Build conditional branches, loops, error handling, and retry logic so the automation handles real-world edge cases."),
        ("04", "fa-vial", "Sandbox Testing", "Every workflow is tested with synthetic data before touching production. We document every edge case."),
        ("05", "fa-eye", "Monitoring Setup", "Alerting rules are configured so you know immediately if an automation fails — not hours later."),
        ("06", "fa-sync", "Ongoing Optimisation", "Retainer clients get monthly reviews: failure rate analysis, performance tuning, and new trigger additions."),
    ],
    features=[
        ("fa-code", "Make.com / n8n Engineering", "Custom multi-step scenarios with error handling, routers, and aggregators."),
        ("fa-plug", "API Integrations", "Connect any system that has an API — CRM, project management, billing, communication."),
        ("fa-clock", "Scheduled Automations", "Time-triggered workflows for reports, reminders, data syncs, and cleanup tasks."),
        ("fa-code-branch", "Conditional Logic", "If/else branches handle exceptions so you don't need manual overrides."),
        ("fa-bell", "Failure Alerts", "Email and Slack alerts when an automation errors, with diagnostic payload included."),
        ("fa-file-alt", "Full Documentation", "Every workflow documented with field maps and trigger conditions."),
    ],
    services_links=[
        ("Workflow Automation", "services/workflow-automation.html"),
        ("API & Integrations", "services/api-software-integration.html"),
        ("Lead & CRM Automation", "services/lead-crm-automation.html"),
    ]
)

# ── solutions/build-a-website.html ───────────────────────
pages_to_write["solutions/build-a-website.html"] = build_solution_page(
    slug="build-a-website",
    title="Build a Website",
    eyebrow="SOLUTIONS / WEBSITES",
    h1="A website that earns trust in five seconds.",
    lead="Most agency websites look expensive and say nothing. We build conversion-engineered websites that speak directly to your buyer's operational problems.",
    problem_cards=[
        ("fa-tachometer-alt", "Slow Load Times", "Every second of load time costs you 7% conversion rate. Bloated page builders and unoptimised assets destroy performance."),
        ("fa-search", "Poor SEO Structure", "Without semantic HTML, structured data, and proper meta configuration, Google can't find you."),
        ("fa-mouse-pointer", "No Clear CTA", "Most sites bury the contact action under multiple clicks. Visitors bounce before they inquire."),
    ],
    workflow_steps=[
        ("01", "fa-pencil-alt", "Content & UX Strategy", "We map the buyer journey first: what does your visitor need to see in the first 5 seconds to stay?"),
        ("02", "fa-palette", "Design System", "Typography, colour palette, component library — defined and approved before development begins."),
        ("03", "fa-code", "Development", "Clean, semantic HTML/CSS with no unnecessary dependencies. Fast on mobile, accessible by default."),
        ("04", "fa-search", "SEO Configuration", "Unique meta per page, structured data, canonical URLs, sitemap, Open Graph, Core Web Vitals pass."),
        ("05", "fa-vial", "QA & Performance", "Cross-browser testing, mobile testing, Lighthouse audit, broken link check before launch."),
        ("06", "fa-rocket", "Launch & Handover", "DNS migration, SSL, monitoring setup, and a Loom walkthrough of the CMS for your team."),
    ],
    features=[
        ("fa-mobile-alt", "Fully Responsive", "Pixel-perfect on mobile, tablet, and desktop — tested on real devices."),
        ("fa-bolt", "Performance-First", "Core Web Vitals pass, optimised images, minimal JS payload."),
        ("fa-search", "SEO-Ready", "Structured data, canonical URLs, meta configuration, sitemap."),
        ("fa-universal-access", "Accessible", "WCAG-compliant: keyboard navigation, colour contrast, screen reader support."),
        ("fa-shield-alt", "Secure", "SSL enforced, no exposed credentials, security headers configured."),
        ("fa-file-code", "Clean Codebase", "Documented, maintainable code you own outright."),
    ],
    services_links=[
        ("Web Applications", "services/web-applications.html"),
        ("WordPress Solutions", "services/wordpress-solutions.html"),
        ("UI/UX Design", "services/ui-ux-design.html"),
    ]
)

# ── solutions/launch-ecommerce.html ──────────────────────
pages_to_write["solutions/launch-ecommerce.html"] = build_solution_page(
    slug="launch-ecommerce",
    title="Launch E-Commerce",
    eyebrow="SOLUTIONS / E-COMMERCE",
    h1="A store that sells while you sleep.",
    lead="We build Shopify stores with product automation, inventory sync, and abandoned cart recovery flows that work around the clock.",
    problem_cards=[
        ("fa-shopping-cart", "Abandoned Carts", "68% of shoppers abandon checkout. Without automated recovery sequences, that revenue is gone permanently."),
        ("fa-boxes", "Manual Inventory", "Tracking stock across Shopify, supplier sheets, and fulfilment manually is error-prone and unscalable."),
        ("fa-users", "No Post-Purchase Flow", "One-time buyers who never get a re-engagement email represent lost lifetime value."),
    ],
    workflow_steps=[
        ("01", "fa-store", "Shopify Store Setup", "Theme configuration, product catalogue import, payment gateway, shipping rules, and tax configuration."),
        ("02", "fa-boxes", "Inventory Automation", "Stock level sync between Shopify and suppliers. Low-stock alerts. Automatic product deactivation on stockout."),
        ("03", "fa-envelope", "Email Flows", "Welcome series, abandoned cart (3-step), post-purchase, win-back — built in Klaviyo or Mailchimp."),
        ("04", "fa-undo", "Returns & Refunds", "Automated return request handling with status updates and CRM logging."),
        ("05", "fa-chart-line", "Analytics Setup", "GA4, Meta Pixel, and Shopify Analytics configured with conversion event tracking."),
        ("06", "fa-rocket", "Launch & CRO Review", "Post-launch review of checkout funnel drop-offs with recommendations for conversion rate optimisation."),
    ],
    features=[
        ("fab fa-shopify", "Shopify Expert Build", "Theme customisation, app integration, and performance optimisation."),
        ("fa-envelope-open-text", "Email Marketing Flows", "Klaviyo or Mailchimp automated sequences for every lifecycle stage."),
        ("fa-boxes", "Inventory Sync", "Automated stock management across channels."),
        ("fa-credit-card", "Payment Optimisation", "Stripe, Klarna, Afterpay configuration to reduce checkout friction."),
        ("fa-chart-bar", "Analytics & Tracking", "GA4, Meta Pixel, and Shopify Analytics with event-level attribution."),
        ("fa-mobile-alt", "Mobile-First UX", "Checkout optimised for mobile shoppers, who represent 70%+ of e-commerce traffic."),
    ],
    services_links=[
        ("Shopify Stores", "services/shopify-stores.html"),
        ("Workflow Automation", "services/workflow-automation.html"),
        ("Digital Marketing", "services/digital-marketing.html"),
    ]
)

# ── solutions/ai-powered-business.html ───────────────────
pages_to_write["solutions/ai-powered-business.html"] = build_solution_page(
    slug="ai-powered-business",
    title="Add AI Capabilities",
    eyebrow="SOLUTIONS / AI",
    h1="Layer intelligence onto your existing stack.",
    lead="You don't need to rebuild everything. We add AI agents, voice bots, and intelligent routing to the systems you already use — without replacing them.",
    problem_cards=[
        ("fa-headset", "Support Backlog", "Your team spends hours answering the same 20 questions. An AI agent handles these instantly at any hour."),
        ("fa-robot", "Missed Automation Opportunities", "LLMs can classify, summarise, and route content — but most businesses don't know where to start."),
        ("fa-phone", "Unattended Inbound Calls", "Calls that go to voicemail outside business hours represent lost revenue that an AI voice agent can capture."),
    ],
    workflow_steps=[
        ("01", "fa-search", "AI Opportunity Audit", "We review your current workflows and identify where AI adds the highest ROI: classification, generation, or decision-making."),
        ("02", "fa-brain", "Model Selection", "We select the right model (OpenAI, Anthropic, Gemini) for each task — not every use case needs the most expensive option."),
        ("03", "fa-plug", "Integration Architecture", "AI is wired into your existing stack: CRM, support desk, website chat, or voice line."),
        ("04", "fa-shield-alt", "Guardrails & Fallbacks", "Every AI workflow has a human escalation path so errors are caught before they reach customers."),
        ("05", "fa-vial", "Prompt Engineering & Testing", "Prompts are tested against 50+ edge cases to ensure consistent, on-brand outputs."),
        ("06", "fa-chart-line", "Performance Monitoring", "Response accuracy, escalation rate, and resolution time tracked and reported monthly."),
    ],
    features=[
        ("fa-comment-dots", "AI Chat Support", "Website chatbot trained on your knowledge base — handles FAQs, booking, and lead capture."),
        ("fa-phone-alt", "AI Voice Agents", "Inbound voice AI that qualifies leads, books appointments, and captures callback requests."),
        ("fa-tags", "Lead Qualification", "AI classifies and scores inbound leads by budget, timeline, and intent before routing to sales."),
        ("fa-file-alt", "Document Processing", "Extract structured data from PDFs, contracts, and forms automatically."),
        ("fa-robot", "Custom AI Agents", "Multi-step AI agents that research, decide, and act — not just respond."),
        ("fa-shield-alt", "Human Escalation", "Every AI workflow includes clear escalation triggers so nothing falls through the cracks."),
    ],
    services_links=[
        ("AI Customer Support", "services/ai-customer-support.html"),
        ("AI Voice & Workflow Agents", "services/ai-voice-workflow-agents.html"),
        ("Custom AI Agents", "services/custom-ai-agents.html"),
    ]
)

# ── academy/index.html (full rebuild) ────────────────────
academy_extra = """
   <!-- INTERNSHIP STRIP -->
   <section style="background:#000; padding: 60px 0;">
      <div class="container">
         <div class="row align-items-center">
            <div class="col-lg-8 wow fadeInLeft">
               <span style="display:block;color:#FF2E3E;font-size:12px;font-weight:700;letter-spacing:3px;text-transform:uppercase;margin-bottom:12px;">PAID INTERNSHIP</span>
               <h3 style="font-family:'Sora',sans-serif;font-size:30px;font-weight:600;color:#fff;letter-spacing:-1px;margin-bottom:12px;">Get paid to learn real systems.</h3>
               <p style="font-size:15px;color:rgba(255,255,255,0.6);line-height:1.7;">Our internship programme places you in live client projects alongside senior engineers. You ship real work, not dummy tasks.</p>
            </div>
            <div class="col-lg-4 text-lg-right mt-4 mt-lg-0 wow fadeInRight">
               <a href="../academy/internship/index.html" class="fv-dual-btn">
                  <span class="fv-btn-pill">VIEW INTERNSHIP</span>
                  <div class="fv-btn-circle"><i class="fa fa-arrow-right arrow-main"></i><i class="fa fa-arrow-right arrow-hover"></i></div>
               </a>
            </div>
         </div>
      </div>
   </section>"""

pages_to_write["academy/index.html"] = build_hub_page(
    "Techtox Academy | Learn Automation, AI & Development",
    "Techtox Academy offers hands-on courses in AI automation, no-code tools, web development, and digital marketing — taught by practitioners, not lecturers.",
    "TECHTOX ACADEMY",
    "Build real skills. Ship real systems.",
    "Our courses are taught by practitioners who build live client systems daily. No fluff, no slides — just tools, workflows, and deployable projects.",
    [
        ("fa-robot", "AI & Automation", "Make.com, n8n, OpenAI, voice agents, and CRM automation from first principles.", "academy/courses/index.html"),
        ("fa-code", "Web & Development", "Modern web development: HTML/CSS, JavaScript, WordPress, Shopify, and API integrations.", "academy/courses/index.html"),
        ("fa-paint-brush", "Creative & Design", "Graphic design, UI/UX, video editing, and social media content production.", "academy/courses/index.html"),
        ("fa-bullhorn", "Digital Marketing", "Meta Ads, Google Ads, email marketing, SEO, and LinkedIn growth.", "academy/courses/index.html"),
        ("fa-graduation-cap", "How It Works", "Cohort-based learning with real project assignments and 1-on-1 mentor review.", "academy/how-it-works.html"),
        ("fa-briefcase", "Paid Internship", "Top graduates are placed into live client projects with a monthly stipend.", "academy/internship/index.html"),
    ],
    prefix="../",
    extra_sections=academy_extra
)

# ── academy/courses/index.html ───────────────────────────
pages_to_write["academy/courses/index.html"] = build_hub_page(
    "Courses | Techtox Academy",
    "Browse all Techtox Academy courses: AI automation, no-code tools, CRM operations, web development, graphic design, digital marketing, and Shopify e-commerce.",
    "ALL COURSES",
    "Pick a track. Build real skills.",
    "Every course is project-based. You finish with a deployable system in your portfolio, not a certificate collecting dust.",
    [
        ("fa-robot", "AI & Automation", "Build Make.com scenarios, n8n workflows, OpenAI integrations, and voice AI agents from scratch.", "academy/courses/index.html"),
        ("fa-tools", "No-Code Tools", "Zapier, Airtable, Notion, Webflow — build full business systems without writing code.", "academy/courses/index.html"),
        ("fa-filter", "CRM & Sales Ops", "Configure Follow Up Boss, GoHighLevel, and HubSpot. Build pipelines, automations, and reports.", "academy/courses/index.html"),
        ("fa-code", "Web Development", "HTML, CSS, JavaScript, WordPress, and Shopify — from first page to deployed product.", "academy/courses/index.html"),
        ("fa-pen-nib", "Graphic Design", "Adobe Illustrator, Photoshop, Figma — brand identity, marketing materials, and UI mockups.", "academy/courses/index.html"),
        ("fa-bullhorn", "Digital Marketing", "Meta Ads, Google Ads, SEO, email marketing, and LinkedIn growth for B2B and B2C.", "academy/courses/index.html"),
        ("fab fa-shopify", "Shopify E-Commerce", "Build, launch, and scale a Shopify store with product automation and email flows.", "academy/courses/index.html"),
    ],
    prefix="../../"
)

# ── academy/internship/index.html ────────────────────────
pages_to_write["academy/internship/index.html"] = build_hub_page(
    "Paid Internship | Techtox Academy",
    "Techtox Academy's paid internship programme places top graduates in live client projects alongside senior engineers. Ship real work, earn a stipend.",
    "PAID INTERNSHIP",
    "Real projects. Real pay. Real experience.",
    "Our internship is not a shadowing programme. You are assigned live client deliverables under senior engineering supervision and paid a monthly stipend for your contribution.",
    [
        ("fa-briefcase", "Live Client Projects", "Work on active Techtox client engagements — not dummy exercises or simulated environments.", None),
        ("fa-users", "Senior Mentorship", "Every intern is paired with a senior engineer who reviews all work before it ships.", None),
        ("fa-money-bill-wave", "Monthly Stipend", "Paid based on track, deliverables, and contribution level. Contact us for current rates.", None),
        ("fa-certificate", "Portfolio Proof", "Every project you ship is documented and can be referenced in your CV and LinkedIn.", None),
        ("fa-globe", "Remote-First", "Work from anywhere in Pakistan. All collaboration is async-first over Slack and Notion.", None),
        ("fa-arrow-right", "Apply Now", "Applications reviewed on a rolling basis. Cohorts start monthly.", "academy/apply.html"),
    ],
    prefix="../../"
)

# ── academy/why.html ─────────────────────────────────────
pages_to_write["academy/why.html"] = build_hub_page(
    "Why Techtox Academy | Learn from Practitioners",
    "Five reasons Techtox Academy outperforms bootcamps and YouTube: practitioner instructors, live client projects, cohort accountability, portfolio outcomes, and job referrals.",
    "WHY TECHTOX ACADEMY",
    "Five reasons this is different.",
    "Most training programmes teach you yesterday's tools using slides from last year. We teach what we use on client projects today.",
    [
        ("fa-hard-hat", "Taught by Practitioners", "Every instructor is a working Techtox engineer who uses these tools on live client systems daily — not a career trainer.", None),
        ("fa-project-diagram", "Live Project Curriculum", "Your assignments are actual business problems, not invented exercises. You finish with deployable systems in your portfolio.", None),
        ("fa-users", "Cohort Accountability", "Small cohorts of 10–15 students. Weekly group sessions, peer review, and async Slack support.", None),
        ("fa-suitcase", "Portfolio Over Certificates", "We help you document and present your projects for LinkedIn and CV. Employers want proof, not paper.", None),
        ("fa-handshake", "Job Referrals", "Top graduates are referred directly to Techtox clients who need operators. We make introductions.", None),
    ],
    prefix="../"
)

# ── academy/faq.html ─────────────────────────────────────
def build_academy_faq(prefix="../"):
    p = prefix
    content = head("Academy FAQ | Techtox Academy", "Answers to common questions about Techtox Academy courses, internship, pricing, prerequisites, and application process.", p)
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += breadcrumb([("Home", "index.html"), ("Academy", "academy/index.html"), ("FAQ", None)], p)
    content += hero("ACADEMY FAQ", "Common questions, honest answers.", "Everything you need to know before you apply to Techtox Academy.", p)
    
    faqs = [
        ("Do I need prior experience?", "No hard prerequisites. For the AI & Automation and Web Development tracks, basic computer literacy is enough. For Design and Marketing tracks, no technical background is needed. For CRM & Sales Ops, some experience with a CRM is helpful but not required."),
        ("How much do courses cost?", "We don't publish prices here because cohort sizes are limited and fees vary by track length. Book a free call and we'll give you full pricing with no pressure."),
        ("Are classes live or recorded?", "Both. Each track has 2 live sessions per week (recorded for later viewing) plus async assignments reviewed by your mentor."),
        ("How long does each course take?", "Most tracks run 6–10 weeks part-time (8–12 hours per week). The internship is 3 months minimum."),
        ("Can I work while studying?", "Yes. Courses are designed for working adults. Live sessions are scheduled in the evenings (PKT) and recordings are available within 24 hours."),
        ("Is the internship guaranteed after the course?", "No — internship spots are competitive and based on your project portfolio and engagement during the course. Typically 20–30% of graduates are offered internship placement."),
        ("What tools will I use?", "Real production tools: Make.com, n8n, OpenAI API, HubSpot, GoHighLevel, Shopify, Figma, Adobe Suite, Meta Ads Manager, Google Ads — depending on your track."),
        ("How do I apply?", "Click Apply Now and fill out the application form. We review applications weekly and schedule an introductory call within 48 hours."),
    ]
    
    content += """
   <!-- FAQ ACCORDION -->
   <section style="background:#ffffff; padding: 80px 0;">
      <div class="container">
         <div class="row justify-content-center">
            <div class="col-lg-8">
               <div class="accordion" id="academyFAQ">"""
    for i, (q, a) in enumerate(faqs):
        expanded = "true" if i == 0 else "false"
        show = " show" if i == 0 else ""
        content += f"""
                  <div class="card wow fadeInUp" data-wow-delay="0.{i+1}s" style="border:none;border-bottom:1px solid #e5e7eb;border-radius:0;margin-bottom:0;">
                     <div class="card-header" style="background:transparent;padding:20px 0;border:none;">
                        <button class="btn btn-link" type="button" data-toggle="collapse" data-target="#faq{i}" aria-expanded="{expanded}" style="font-family:'Sora',sans-serif;font-size:16px;font-weight:600;color:#000;text-decoration:none;padding:0;text-align:left;width:100%;">
                           {q} <i class="fa fa-angle-down" style="float:right;color:#FF2E3E;"></i>
                        </button>
                     </div>
                     <div id="faq{i}" class="collapse{show}" data-parent="#academyFAQ">
                        <div class="card-body" style="padding:0 0 20px;font-size:15px;color:#6b7280;line-height:1.7;">{a}</div>
                     </div>
                  </div>"""
    content += """
               </div>
            </div>
         </div>
      </div>
   </section>"""
    
    content += "\n" + cta_split(p)
    content += "\n" + chatbot()
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

pages_to_write["academy/faq.html"] = build_academy_faq("../")

# ── industries.html (root hub) ───────────────────────────
pages_to_write["industries.html"] = build_hub_page(
    "Industries | Techtox",
    "Techtox builds automation systems and digital infrastructure for real estate, B2B SaaS, e-commerce, legal, healthcare, and financial services operators.",
    "INDUSTRIES",
    "Built for operators, not generalists.",
    "We've engineered systems across 6 vertical markets. Each industry page shows the specific problems we solve and the tools we integrate.",
    [
        ("fa-building", "Real Estate", "Speed-to-lead pipelines, CRM sync, and follow-up automation for property firms using Follow Up Boss, kvCORE, and GoHighLevel.", "industries/real-estate.html"),
        ("fa-cloud", "B2B SaaS", "Trial activation flows, churn prevention automations, and product-led growth systems for SaaS companies.", "industries/b2b-saas.html"),
        ("fa-shopping-cart", "E-Commerce", "Shopify automation, abandoned cart recovery, inventory sync, and post-purchase lifecycle flows.", "industries/ecommerce.html"),
        ("fa-balance-scale", "Legal Practices", "Client intake automation, document workflows, and matter management system integrations.", "industries/legal.html"),
        ("fa-heartbeat", "Healthcare", "Appointment booking automation, patient reminder systems, and EHR integration workflows.", "industries/healthcare.html"),
        ("fa-chart-line", "Financial Services", "Lead qualification automation, compliance document workflows, and reporting dashboards.", "industries/financial.html"),
    ],
    prefix=""
)

# ── solutions.html (root redirect/hub) ───────────────────
pages_to_write["solutions.html"] = build_hub_page(
    "Solutions | Techtox",
    "Six outcome-focused solutions for real estate, SaaS, and e-commerce operators. Speed-to-lead, CRM integration, automation, websites, and AI.",
    "SOLUTIONS",
    "Pick the outcome you need.",
    "We don't sell technology — we sell outcomes. Every solution is scoped to deliver a measurable operational result.",
    [
        ("fa-bolt", "Speed-to-Lead Engine", "Route every property inquiry to your CRM and sales rep within 60 seconds.", "solutions/speed-to-lead.html"),
        ("fa-cogs", "Automate Processes", "Replace repetitive manual workflows with multi-step automations that run 24/7.", "solutions/automate-business-processes.html"),
        ("fa-sync", "CRM Integration", "Connect your forms, portals, and ads to Follow Up Boss, HubSpot, GoHighLevel, or Salesforce.", "solutions/crm-integration.html"),
        ("fa-laptop-code", "Build a Website", "Professional, conversion-engineered websites built static-first.", "solutions/build-a-website.html"),
        ("fa-shopping-bag", "Launch E-Commerce", "Shopify stores with product automation and customer lifecycle flows.", "solutions/launch-ecommerce.html"),
        ("fa-brain", "Add AI Capabilities", "Layer AI agents, voice bots, and intelligent routing onto your existing stack.", "solutions/ai-powered-business.html"),
    ],
    prefix=""
)

# ── resources/index.html ─────────────────────────────────
pages_to_write["resources/index.html"] = build_hub_page(
    "Resources | Techtox",
    "Techtox resources: blog articles on automation and digital systems, FAQ, and free discovery call booking.",
    "RESOURCES",
    "Knowledge for operators who build.",
    "Articles, guides, and answers for founders and operations leads who want to understand automation before they buy it.",
    [
        ("fa-newspaper", "Blog", "In-depth articles on lead automation, CRM configuration, AI agents, and operational systems.", "blog/index.html"),
        ("fa-question-circle", "FAQ", "Common questions about working with Techtox, our process, pricing structure, and delivery timelines.", "faq.html"),
        ("fa-calendar-check", "Book a Discovery Call", "30-minute call to map your current workflow and identify your highest-impact automation opportunity.", "contact.html"),
    ],
    prefix="../"
)

# ── blog/index.html ──────────────────────────────────────
def build_blog_index(prefix="../"):
    p = prefix
    content = head("Blog | Techtox", "Automation guides, CRM configuration deep-dives, and AI agent tutorials from the Techtox engineering team.", p)
    content += "\n<body>\n"
    content += nav(p) + "\n"
    content += hero("BLOG", "Operational intelligence for builders.", "Practical articles on automation architecture, CRM setup, and AI integration — written by engineers who build these systems daily.", p)
    
    content += f"""
   <!-- BLOG COMING SOON -->
   <section style="background:#ffffff; padding: 100px 0;">
      <div class="container">
         <div class="row justify-content-center text-center">
            <div class="col-lg-6">
               <div class="wow fadeInUp" style="background:#f9fafb;border:1px solid #e5e7eb;border-radius:16px;padding:60px 40px;">
                  <i class="fa fa-newspaper" style="font-size:48px;color:#FF2E3E;margin-bottom:24px;display:block;"></i>
                  <h2 style="font-family:'Sora',sans-serif;font-size:28px;font-weight:600;color:#000;letter-spacing:-1px;margin-bottom:16px;">Articles coming soon</h2>
                  <p style="font-size:15px;color:#6b7280;line-height:1.7;margin-bottom:32px;">We're currently building our content library. The first batch of articles covers speed-to-lead architecture, Make.com best practices, and CRM data hygiene. Subscribe to get notified.</p>
                  <a href="{p}contact.html" class="fv-dual-btn" style="display:inline-flex;">
                     <span class="fv-btn-pill">GET NOTIFIED</span>
                     <div class="fv-btn-circle"><i class="fa fa-arrow-right arrow-main"></i><i class="fa fa-arrow-right arrow-hover"></i></div>
                  </a>
               </div>
            </div>
         </div>
      </div>
   </section>"""
    
    content += "\n" + footer(p)
    content += "\n" + scripts(p)
    return content

pages_to_write["blog/index.html"] = build_blog_index("../")

# ============================================================
# WRITE ALL PAGES
# ============================================================
written = []
errors = []

for rel_path, html_content in pages_to_write.items():
    full_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    try:
        open(full_path, 'w', encoding='utf-8').write(html_content)
        written.append(rel_path)
        print(f"✅ {rel_path}")
    except Exception as e:
        errors.append((rel_path, str(e)))
        print(f"❌ {rel_path}: {e}")

print(f"\n✅ Written {len(written)} pages")
if errors:
    print(f"❌ {len(errors)} errors:")
    for p, e in errors:
        print(f"   {p}: {e}")

# ============================================================
# UPDATE FOOTERS on all service/industry/academy pages
# ============================================================
print("\n── Updating footers ──")

def get_footer_prefix(filepath):
    rel = os.path.relpath(filepath, ROOT)
    parts = rel.split(os.sep)
    depth = len(parts) - 1
    return "../" * depth

updated_footers = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in ['.agents', '.claude', '.cursor', 'scripts', 'node_modules', '.git', 'scss', 'fonts', 'img', 'css', 'js', 'docs', 'scratch']]
    for fname in filenames:
        if not fname.endswith('.html'): continue
        filepath = os.path.join(dirpath, fname)
        # Skip root index.html
        if os.path.abspath(filepath) == os.path.abspath(os.path.join(ROOT, 'index.html')): continue
        # Skip newly written pages (they already have the right footer)
        rel = os.path.relpath(filepath, ROOT).replace('\\', '/')
        if rel in pages_to_write: continue
        
        content = open(filepath, 'r', encoding='utf-8', errors='ignore').read()
        
        # Only update if it has a footer element and old-style footer (missing new columns)
        if '<footer' not in content: continue
        # Check if already has updated footer (has Solutions and Academy columns)
        if 'footer-box' in content and 'solutions/speed-to-lead' in content: continue
        
        p = get_footer_prefix(filepath)
        new_footer_html = f"""<!-- FOOTER -->
   <footer id="footerSection"><div class="container"><div class="row">
      <div class="col-lg-3 mb-5 mb-lg-0">
         <a class="logo d-flex align-items-center" href="{p}index.html">
            <img src="{p}img/logo-dark.png" alt="Techtox Logo" style="height:40px; width: auto; margin-right:12px;">
         </a>
         <p class="about">Operational automation, custom software, and digital systems engineered from Islamabad for global operators.</p>
         <div class="social-links">
            <a href="https://wa.me/923425034517" target="_blank" rel="noopener" aria-label="WhatsApp"><i class="fab fa-whatsapp"></i></a>
            <a href="https://www.linkedin.com/company/Techtox" target="_blank" rel="noopener" aria-label="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
            <a href="mailto:contact@techtox.co" aria-label="Email"><i class="fa fa-envelope"></i></a>
         </div>
      </div>
      <div class="col-6 col-lg-2 mb-4 mb-lg-0"><div class="footer-box"><p class="title">Company</p><a href="{p}about.html">About</a><a href="{p}process.html">How We Work</a><a href="{p}services.html">All Services</a><a href="{p}industries/real-estate.html">Real Estate</a></div></div>
      <div class="col-6 col-lg-2 mb-4 mb-lg-0"><div class="footer-box"><p class="title">Solutions</p><a href="{p}solutions/speed-to-lead.html">Speed-to-Lead</a><a href="{p}solutions/automate-business-processes.html">Automation</a><a href="{p}solutions/crm-integration.html">CRM Sync</a><a href="{p}solutions/build-a-website.html">Websites</a></div></div>
      <div class="col-6 col-lg-2 mb-4 mb-lg-0"><div class="footer-box"><p class="title">Academy</p><a href="{p}academy/index.html">Academy Hub</a><a href="{p}academy/courses/index.html">Courses</a><a href="{p}academy/internship/index.html">Internship</a><a href="{p}academy/apply.html">Apply Now</a></div></div>
      <div class="col-6 col-lg-3"><div class="footer-box"><p class="title">Resources</p><a href="{p}blog/index.html">Blog</a><a href="{p}faq.html">FAQ</a><a href="mailto:contact@techtox.co">contact@techtox.co</a><a href="https://wa.me/923425034517" target="_blank" rel="noopener">+92 342 5034517 (WhatsApp)</a><a href="{p}contact.html">Islamabad, Pakistan</a></div></div>
   </div><div class="row mt-5 pt-4 footer-bottom"><div class="col-md-6"><p>&copy; 2026 Techtox. All rights reserved.</p></div><div class="col-md-6 text-md-right"><a href="{p}terms.html" class="mr-4">Terms and Conditions</a><a href="{p}privacy.html">Privacy Policy</a></div></div></div>
      <div class="rdf-scene" id="ridgelineScene">
         <canvas id="ridgelineCanvas" aria-hidden="true"></canvas>
         <div id="ridgelineAlt" class="rdf-alt" aria-hidden="true"><b></b><i></i><span id="ridgelineAltText"></span></div>
      </div></footer>"""
        
        # Find old footer and replace
        footer_start = content.find('<footer')
        footer_end = content.find('</footer>')
        if footer_start == -1 or footer_end == -1: continue
        footer_end += len('</footer>')
        
        new_content = content[:footer_start] + new_footer_html + content[footer_end:]
        open(filepath, 'w', encoding='utf-8').write(new_content)
        updated_footers.append(rel)
        print(f"  🦶 footer updated: {rel}")

print(f"\n✅ Footers updated on {len(updated_footers)} pages")
print("\n✅ All done!")
