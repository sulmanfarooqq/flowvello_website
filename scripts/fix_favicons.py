import os

files_to_fix = [
    'academy/apply.html',
    'academy/courses/ai-automation.html',
    'academy/courses/crm-sales-ops.html',
    'academy/courses/digital-marketing.html',
    'academy/courses/graphic-design.html',
    'academy/courses/index.html',
    'academy/courses/no-code-tools.html',
    'academy/courses/shopify-ecommerce.html',
    'academy/courses/web-development.html',
    'academy/faq.html',
    'academy/how-it-works.html',
    'academy/index.html',
    'academy/internship/index.html',
    'academy/why.html',
    'ai-voice-workflow-agents.html',
    'blog/index.html',
    'industries.html',
    'lead-crm-automation.html',
    'process.html',
    'resources/index.html',
    'services/ai-agents.html',
    'services/api-system-integration.html',
    'services/business-reporting-dashboards.html',
    'services/calling-agents.html',
    'services/custom-ai-agents.html',
    'services/executive-dashboards.html',
    'services/gohighlevel.html',
    'services/sales-automation.html',
    'services/web-based-games.html',
    'services/workflow-automation.html',
    'solutions.html',
    'solutions/ai-powered-business.html',
    'solutions/automate-business-processes.html',
    'solutions/build-a-website.html',
    'solutions/crm-integration.html',
    'solutions/index.html',
    'solutions/launch-ecommerce.html',
    'solutions/speed-to-lead.html',
]

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fixed = 0
skipped = 0

for rel_path in files_to_fix:
    full_path = os.path.join(base, rel_path.replace('/', os.sep))
    if not os.path.exists(full_path):
        print(f'SKIP (not found): {rel_path}')
        skipped += 1
        continue

    with open(full_path, encoding='utf-8', errors='ignore') as f:
        content = f.read()

    if 'favicon' in content.lower():
        print(f'SKIP (already has favicon): {rel_path}')
        skipped += 1
        continue

    # Determine depth for relative path to img/
    depth = rel_path.count('/')
    prefix = '../' * depth

    favicon_tag = (
        '    <!-- FAVICON -->\n'
        '    <link rel="icon" type="image/x-icon" href="' + prefix + 'img/favicon.ico">\n'
    )

    if '</head>' in content:
        content = content.replace('</head>', favicon_tag + '</head>', 1)
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        fixed += 1
        print(f'FIXED: {rel_path}')
    else:
        print(f'WARN (no </head>): {rel_path}')

print(f'\nDone. Fixed={fixed}, Skipped={skipped}')
