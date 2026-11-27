"""
update_footer_and_cta.py —
1. Removes #ridgelineScene & ridgeline.js from every HTML page EXCEPT index.html,
   and sets footer padding-bottom: 40px !important; so footer fits cleanly at page end.
2. Ensures the exact index.html 'Ready to automate and scale?' split CTA
   (#contactArea / .fv-cta-split) appears above the footer on every non-homepage
   content page (replacing old #contactArea or <!-- CTA SPLIT --> or <!-- REAL ESTATE FLAGSHIP CROSS-SELL --> if needed, or inserting right before footer).
   Skips redirect stubs (lead-crm-automation.html, ai-voice-workflow-agents.html) and 404.html / privacy.html / terms.html / contact.html? Wait: let's include all content pages and only skip redirect stubs!
"""
import os, re

ROOT = r"c:\Users\my\Desktop\chatgpt"

def get_prefix(filepath):
    rel = os.path.relpath(filepath, ROOT)
    depth = len(rel.split(os.sep)) - 1
    return "../" * depth

def make_cta(p):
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
   </section>
"""

updated_footer = 0
updated_cta = 0

for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in ['.agents', '.claude', '.cursor', 'scripts', 'node_modules', '.git', 'scss', 'fonts', 'img', 'css', 'js', 'docs', 'scratch']]
    for fname in filenames:
        if not fname.endswith('.html'):
            continue
        fp = os.path.join(dirpath, fname)
        rel = os.path.relpath(fp, ROOT).replace('\\', '/')
        # NEVER touch index.html
        if rel == 'index.html':
            continue
        # Skip redirect stubs
        if rel in ['lead-crm-automation.html', 'ai-voice-workflow-agents.html']:
            continue

        c = open(fp, 'r', encoding='utf-8', errors='ignore').read()
        orig = c
        p = get_prefix(fp)

        # 1. Remove ridgelineScene block inside footer
        c = re.sub(r'\s*<!-- RIDGELINE DITHER MOUNTAIN ART -->\s*<div class="rdf-scene" id="ridgelineScene">.*?</div>\s*(?=</footer>)', '\n   ', c, flags=re.DOTALL)
        c = re.sub(r'\s*<div class="rdf-scene" id="ridgelineScene">.*?</div>\s*(?=</footer>)', '\n   ', c, flags=re.DOTALL)

        # Remove ridgeline.js script tag
        c = re.sub(r'\s*<script src="[^"]*ridgeline\.js"></script>', '', c)

        # Ensure footerSection has padding-bottom: 40px !important; so no extra gap or cramped bottom
        if '<footer id="footerSection">' in c:
            c = c.replace('<footer id="footerSection">', '<footer id="footerSection" style="padding-bottom: 40px !important;">')
        elif '<footer id="footerSection"' in c and 'padding-bottom' not in c.split('<footer id="footerSection"')[1].split('>')[0]:
            c = c.replace('<footer id="footerSection"', '<footer id="footerSection" style="padding-bottom: 40px !important;"', 1)

        if c != orig:
            updated_footer += 1

        # 2. Replace/ensure exact split CTA above footer (skip contact.html since it's already the contact/booking page)
        if rel != 'contact.html' and '<footer' in c:
            cta_html = make_cta(p)
            # Remove any existing #contactArea section or <!-- CTA SPLIT --> section or <!-- CLOSING CTA (SPLIT) --> section
            # Pattern A: <!-- CLOSING CTA (SPLIT) --> ... </section>
            new_c, n1 = re.subn(r'<!-- CLOSING CTA \(SPLIT\) -->\s*<section[^>]*>.*?</section>', cta_html.strip(), c, flags=re.DOTALL)
            if n1 > 0:
                c = new_c
                updated_cta += 1
            else:
                # Pattern B: <!-- CTA SPLIT --> ... </section>
                new_c, n2 = re.subn(r'<!-- CTA SPLIT -->\s*<section[^>]*>.*?</section>', cta_html.strip(), c, flags=re.DOTALL)
                if n2 > 0:
                    c = new_c
                    updated_cta += 1
                else:
                    # Pattern C: <section[^>]*id="contactArea"[^>]*>.*?</section>
                    new_c, n3 = re.subn(r'<section[^>]*id="contactArea"[^>]*>.*?</section>', cta_html.strip(), c, flags=re.DOTALL)
                    if n3 > 0:
                        c = new_c
                        updated_cta += 1
                    else:
                        # Pattern D: <section[^>]*class="[^"]*fv-cta-split[^"]*"[^>]*>.*?</section>
                        new_c, n4 = re.subn(r'<section[^>]*class="[^"]*fv-cta-split[^"]*"[^>]*>.*?</section>', cta_html.strip(), c, flags=re.DOTALL)
                        if n4 > 0:
                            c = new_c
                            updated_cta += 1
                        else:
                            # Pattern E: insert right before <!-- FOOTER --> or <footer
                            footer_marker = c.find('<!-- FOOTER -->')
                            if footer_marker == -1:
                                footer_marker = c.find('<footer')
                            if footer_marker != -1:
                                c = c[:footer_marker] + cta_html + '\n   ' + c[footer_marker:]
                                updated_cta += 1

        if c != orig:
            open(fp, 'w', encoding='utf-8').write(c)

print(f"Updated footer (removed ridgeline art + normalized padding): {updated_footer} files")
print(f"Updated/inserted split CTA above footer: {updated_cta} files")
