"""
inject_nav.py  —  Injects the master 7-section nav into all pages that lack it.
Handles path depth: root, /services/, /industries/, /solutions/, /academy/, /academy/courses/, /academy/internship/, /resources/, /blog/
"""
import os, re

ROOT = r"c:\Users\my\Desktop\chatgpt"

# ── Master nav (root-level paths, e.g. href="services/...") ─────────────────
# This is copied verbatim from index.html lines 114-327
# We'll inject this and then do path substitutions for subdir pages.
NAV_ROOT = '''      <!-- NAVIGATION -->
   <nav id="navigration" class="navbar fixed-top p-0">
      <div class="container">
         <a class="logo d-flex align-items-center" href="index.html" style="text-decoration: none;"><img src="img/logo.png" alt="Techtox Logo" style="height: 36px; width: auto;"></a>
         <div class="sidenav">
            <div class="header">
               <a class="logo d-lg-none d-flex align-items-center" href="index.html" style="text-decoration: none;"><img src="img/logo.png" alt="Techtox Logo" style="height: 36px; width: auto;"></a>
               <a href="#" class="d-lg-none" id="showsidenav"><i class="fa fa-times" style="font-size: 28px; color: #ffffff; cursor: pointer;"></i></a>
            </div>
             <ul class="mb-0 position-relative d-lg-flex align-items-center" id="main-nav-list">
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#companyDropdown" aria-expanded="false" aria-haspopup="true">Company <i class="fa fa-angle-down"></i></a>
                   <div id="companyDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 240px; background: #ffffff;">
                       <a class="dropdown-item" href="about.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-info-circle" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> About Techtox</a>
                       <a class="dropdown-item" href="process.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-project-diagram" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> How We Work</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#servicesDropdown" aria-expanded="false" aria-haspopup="true">Services <i class="fa fa-angle-down"></i></a>
<style>
.nested-services-menu {
    padding: 10px; 
    border-radius: 8px; 
    box-shadow: 0 10px 25px rgba(0,0,0,0.1); 
    border: 1px solid #e5e7eb; 
    min-width: 280px; 
    background: #ffffff;
    list-style: none;
    margin: 0;
}
.dropdown-submenu {
    position: relative;
    padding: 2px 0;
}
.dropdown-submenu > .dropdown-menu {
    top: 0;
    left: 100%;
    margin-top: -5px;
    display: none;
    border-radius: 8px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    border: 1px solid #e5e7eb;
    min-width: 260px;
    background: #ffffff;
    padding: 10px;
}
.dropdown-submenu:hover > .dropdown-menu {
    display: block;
}
.nested-item {
    padding: 10px 15px !important;
    font-weight: 500 !important;
    font-size: 15px !important;
    color: #374151 !important;
    border-radius: 6px;
    transition: all 0.2s;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}
.nested-item:hover {
    background-color: #f9fafb !important;
    color: #000000 !important;
}
.nested-subitem {
    padding: 8px 15px !important;
    font-weight: 500 !important;
    font-size: 14px !important;
    color: #4b5563 !important;
    border-radius: 6px;
    transition: all 0.2s;
    display: flex !important;
    align-items: center !important;
}
.nested-subitem:hover {
    background-color: #f9fafb !important;
    color: #FF2E3E !important;
}
@media (max-width: 991px) {
    .dropdown-submenu > .dropdown-menu {
        display: block;
        position: static;
        box-shadow: none;
        border: none;
        padding-left: 20px;
        margin-top: 5px;
        background: transparent;
    }
    .nested-item i.fa-angle-right { display: none; }
}
</style>

<div id="servicesDropdown" class="dropdown-menus collapse" style="padding:0; border:none; box-shadow:none; background:transparent;">
   <ul class="nested-services-menu">
       <li class="dropdown-submenu">
           <a class="dropdown-item nested-item" href="#">
               <span><i class="fa fa-code" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Development</span>
               <i class="fa fa-angle-right" style="color: #9ca3af;"></i>
           </a>
           <ul class="dropdown-menu">
               <li><a class="dropdown-item nested-subitem" href="services/web-applications.html"><i class="fal fa-globe" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Web Applications</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/api-software-integration.html"><i class="fal fa-plug" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> API &amp; Integrations</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/wordpress-solutions.html"><i class="fab fa-wordpress" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> WordPress Solutions</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/shopify-stores.html"><i class="fab fa-shopify" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Shopify Stores</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/desktop-applications.html"><i class="fal fa-desktop" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Desktop Apps</a></li>
           </ul>
       </li>

       <li class="dropdown-submenu">
           <a class="dropdown-item nested-item" href="#">
               <span><i class="fal fa-robot" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Automation</span>
               <i class="fa fa-angle-right" style="color: #9ca3af;"></i>
           </a>
           <ul class="dropdown-menu">
                <li><a class="dropdown-item nested-subitem" href="services/lead-crm-automation.html"><i class="fal fa-filter" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Lead &amp; CRM Automation</a></li>
                <li><a class="dropdown-item nested-subitem" href="services/appointment-follow-up-automation.html"><i class="fal fa-calendar-check" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Appointment &amp; Follow-up</a></li>
                <li><a class="dropdown-item nested-subitem" href="services/ai-customer-support.html"><i class="fal fa-headset" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> AI Customer Support</a></li>
                <li><a class="dropdown-item nested-subitem" href="services/custom-dashboards.html"><i class="fal fa-chart-pie" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Reporting &amp; Dashboards</a></li>
                <li><a class="dropdown-item nested-subitem" href="services/workflow-automation.html"><i class="fal fa-cogs" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Workflow Automation</a></li>
                <li><a class="dropdown-item nested-subitem" href="services/ai-voice-workflow-agents.html"><i class="fal fa-robot" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Voice &amp; Workflow Agents</a></li>
           </ul>
       </li>
       
       <li class="dropdown-submenu">
           <a class="dropdown-item nested-item" href="#">
               <span><i class="fa fa-paint-brush" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Creative</span>
               <i class="fa fa-angle-right" style="color: #9ca3af;"></i>
           </a>
           <ul class="dropdown-menu">
               <li><a class="dropdown-item nested-subitem" href="services/ui-ux-design.html"><i class="fa fa-mobile-alt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> UI/UX Design</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/graphic-design.html"><i class="fa fa-pen-nib" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Graphic Design</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/video-editing.html"><i class="fa fa-video" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Video Editing</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/social-media-design.html"><i class="fa fa-share-alt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Social Media Design</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/3d-vfx.html"><i class="fa fa-cube" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> 3D &amp; VFX</a></li>
           </ul>
       </li>

       <li class="dropdown-submenu">
           <a class="dropdown-item nested-item" href="#">
               <span><i class="fa fa-bullhorn" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Marketing</span>
               <i class="fa fa-angle-right" style="color: #9ca3af;"></i>
           </a>
           <ul class="dropdown-menu">
               <li><a class="dropdown-item nested-subitem" href="services/linkedin-growth.html"><i class="fab fa-linkedin" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> LinkedIn Growth</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/digital-marketing.html"><i class="fa fa-ad" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Digital Marketing</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/email-marketing.html"><i class="fa fa-envelope-open-text" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Email Marketing</a></li>
               <li><a class="dropdown-item nested-subitem" href="services/freelancing-platform-management.html"><i class="fa fa-briefcase" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Platform Management</a></li>
           </ul>
       </li>

       <li><hr class="dropdown-divider" style="margin: 8px 0; border-top: 1px solid #e5e7eb;"></li>
       <li>
           <a class="dropdown-item nested-item" href="services.html" style="color: #FF2E3E !important; font-weight: 600 !important; justify-content: flex-start !important;">
               <i class="fa fa-arrow-right" style="width:20px; margin-right:8px;"></i> Explore All Services
           </a>
       </li>
   </ul>
</div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#solutionsDropdown" aria-expanded="false" aria-haspopup="true">Solutions <i class="fa fa-angle-down"></i></a>
                   <div id="solutionsDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 290px; background: #ffffff;">
                       <a class="dropdown-item" href="solutions/speed-to-lead.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-bolt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Speed-to-Lead Engine</a>
                       <a class="dropdown-item" href="solutions/automate-business-processes.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-cogs" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Automate Processes</a>
                       <a class="dropdown-item" href="solutions/crm-integration.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-sync" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> CRM Integration</a>
                       <a class="dropdown-item" href="solutions/build-a-website.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-laptop-code" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Build a Website</a>
                       <a class="dropdown-item" href="solutions/launch-ecommerce.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-shopping-bag" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Launch E-Commerce</a>
                       <a class="dropdown-item" href="solutions/ai-powered-business.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-brain" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Add AI Capabilities</a>
                       <hr class="dropdown-divider" style="margin: 8px 0; border-top: 1px solid #e5e7eb;">
                       <a class="dropdown-item" href="solutions/index.html" style="padding: 10px; font-weight: 600; font-size: 14px; color: #FF2E3E;"><i class="fa fa-arrow-right" style="width:20px; margin-right:8px; display:inline-block; text-align:center;"></i> View All Solutions</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#industriesDropdown" aria-expanded="false" aria-haspopup="true">Industries <i class="fa fa-angle-down"></i></a>
                   <div id="industriesDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 260px; background: #ffffff;">
                       <a class="dropdown-item" href="industries/real-estate.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-building" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Real Estate</a>
                       <a class="dropdown-item" href="industries/b2b-saas.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-cloud" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> B2B SaaS</a>
                       <a class="dropdown-item" href="industries/ecommerce.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-shopping-cart" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> E-Commerce</a>
                       <a class="dropdown-item" href="industries/legal.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-balance-scale" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Legal Practices</a>
                       <a class="dropdown-item" href="industries/healthcare.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-heartbeat" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Healthcare</a>
                       <a class="dropdown-item" href="industries/financial.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-chart-line" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Financial Services</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#academyDropdown" aria-expanded="false" aria-haspopup="true">Academy <i class="fa fa-angle-down"></i></a>
                   <div id="academyDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 270px; background: #ffffff;">
                       <a class="dropdown-item" href="academy/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-graduation-cap" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Academy Hub</a>
                       <a class="dropdown-item" href="academy/courses/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-book-open" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Courses</a>
                       <a class="dropdown-item" href="academy/internship/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-briefcase" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Paid Internship</a>
                       <a class="dropdown-item" href="academy/how-it-works.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-route" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> How It Works</a>
                       <a class="dropdown-item" href="academy/why.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-shield-alt" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Why Techtox Academy</a>
                       <a class="dropdown-item" href="academy/faq.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-question-circle" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Academy FAQ</a>
                       <hr class="dropdown-divider" style="margin: 8px 0; border-top: 1px solid #e5e7eb;">
                       <a class="dropdown-item" href="academy/apply.html" style="padding: 10px; font-weight: 600; font-size: 14px; color: #FF2E3E;"><i class="fa fa-arrow-right" style="width:20px; margin-right:8px; display:inline-block; text-align:center;"></i> Apply Now</a>
                   </div>
                </li>
                <li class="nav-item dropdown">
                   <a class="nav-link dropdown-toggle" data-toggle="collapse" href="#resourcesDropdown" aria-expanded="false" aria-haspopup="true">Resources <i class="fa fa-angle-down"></i></a>
                   <div id="resourcesDropdown" class="dropdown-menus collapse" style="padding: 15px; border-radius: 8px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e5e7eb; min-width: 230px; background: #ffffff;">
                       <a class="dropdown-item" href="resources/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-folder-open" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Resources Hub</a>
                       <a class="dropdown-item" href="blog/index.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-newspaper" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> Blog</a>
                       <a class="dropdown-item" href="faq.html" style="padding: 10px; font-weight: 500; font-size: 15px;"><i class="fa fa-question" style="width:20px; color:#FF2E3E; margin-right:8px; display:inline-block; text-align:center;"></i> FAQ</a>
                   </div>
                </li>
                <li class="nav-item"><a class="nav-link" href="contact.html">Contact Us</a></li>
             </ul>
         </div>
         <a href="contact.html" class="fv-nav-circle d-none d-md-flex" aria-label="Let's Connect">
            <i class="fa fa-arrow-right arrow-main"></i>
            <i class="fa fa-arrow-right arrow-hover"></i>
         </a>
         <div id="hamburger" class="d-lg-none"><i class="fa fa-bars" style="font-size: 28px; color: #ffffff; cursor: pointer;"></i></div>
      </div>
   </nav>'''

def get_prefix(filepath):
    """Return relative prefix based on file depth from ROOT."""
    rel = os.path.relpath(filepath, ROOT)
    parts = rel.split(os.sep)
    depth = len(parts) - 1  # dirs above file
    if depth == 0:
        return ""          # root level
    elif depth == 1:
        return "../"       # one subdir
    elif depth == 2:
        return "../../"    # two subdirs deep
    else:
        return "../" * depth

def adjust_nav_paths(nav_html, prefix):
    """Replace root-relative hrefs/srcs in nav with prefixed ones."""
    if prefix == "":
        return nav_html
    # Replace href="X" and src="X" where X is not # and not http
    def replacer(m):
        attr = m.group(1)   # href or src
        val  = m.group(2)   # the path value
        if val.startswith('#') or val.startswith('http') or val.startswith('//'):
            return m.group(0)
        return f'{attr}="{prefix}{val}"'
    return re.sub(r'(href|src)="([^"]*)"', replacer, nav_html)

def find_old_nav_bounds(content):
    """Find the start/end of the existing <nav ...> block."""
    # Look for the nav tag
    nav_start = content.find('<nav ')
    if nav_start == -1:
        nav_start = content.find('<nav\n')
    if nav_start == -1:
        return None, None
    # Walk backwards to capture the comment if present
    comment_search = content.rfind('<!-- NAVIGATION', 0, nav_start)
    if comment_search != -1 and nav_start - comment_search < 100:
        nav_start = comment_search
    # Find matching </nav>
    nav_end = content.find('</nav>', nav_start)
    if nav_end == -1:
        return None, None
    nav_end += len('</nav>')
    return nav_start, nav_end

files_updated = []
files_skipped = []
files_no_nav = []

for dirpath, dirnames, filenames in os.walk(ROOT):
    # Skip .agents, scripts, node_modules, etc.
    dirnames[:] = [d for d in dirnames if d not in ['.agents', '.claude', '.cursor', 'scripts', 'node_modules', '.git', 'scss', 'fonts', 'img', 'css', 'js', 'docs', 'scratch']]
    
    for fname in filenames:
        if not fname.endswith('.html'):
            continue
        filepath = os.path.join(dirpath, fname)
        # Skip index.html (already has correct nav)
        if os.path.abspath(filepath) == os.path.abspath(os.path.join(ROOT, 'index.html')):
            continue
        # Skip scripts backup
        if 'scripts' in dirpath:
            continue

        content = open(filepath, 'r', encoding='utf-8', errors='ignore').read()
        
        # Skip if already has new 7-section nav
        if 'nav-mega-dropdown' in content or 'mega-menu' in content:
            files_skipped.append(filepath)
            continue
        # Also skip if it already has the new nav (check for solutionsDropdown + academyDropdown)
        if 'solutionsDropdown' in content and 'academyDropdown' in content:
            files_skipped.append(filepath)
            continue

        prefix = get_prefix(filepath)
        new_nav = adjust_nav_paths(NAV_ROOT, prefix)

        nav_start, nav_end = find_old_nav_bounds(content)
        if nav_start is None:
            files_no_nav.append(filepath)
            continue

        new_content = content[:nav_start] + new_nav + content[nav_end:]
        open(filepath, 'w', encoding='utf-8').write(new_content)
        files_updated.append(os.path.relpath(filepath, ROOT))

print(f"\n✅ Updated nav on {len(files_updated)} files:")
for f in sorted(files_updated):
    print(f"   {f}")
print(f"\n⏭  Skipped (already has new nav): {len(files_skipped)}")
print(f"\n⚠️  No nav found (needs manual check): {len(files_no_nav)}")
for f in files_no_nav:
    print(f"   {f}")
