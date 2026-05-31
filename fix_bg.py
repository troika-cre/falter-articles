import os

DST = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-bg"

for filename in sorted(os.listdir(DST)):
    if not filename.endswith('.html'):
        continue
    
    path = os.path.join(DST, filename)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix: In BG pages, DE should NOT be lang-current, BG should be
    # Currently DE is lang-current (from German source), BG was set correctly
    # But BG needs to be the active one. Let's check...
    
    # The German source has: <a class="lang-current" href="../falter-de/...">DE</a>
    # The script changed the BG link to have lang-current by adding class
    # So now there are TWO lang-current links. Fix: remove lang-current from DE
    
    # Remove lang-current from DE link
    content = content.replace(
        'class="lang-current" href="../falter-de/',
        'href="../falter-de/'
    )
    
    # Make sure BG has lang-current (it should already)
    # Check if there's a BG link without lang-current
    if 'href="../falter-bg/' not in content.replace('class="lang-current" href="../falter-bg/', ''):
        # All BG links already have lang-current
        pass
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Fixed lang-bar in all files.")
