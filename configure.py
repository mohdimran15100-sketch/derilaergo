"""Usage: python configure.py https://yourdomain.com "https://YOUR-HOPLINK.hop.clickbank.net/?tid=yourtid"
Replaces the domain + affiliate placeholders in every html/txt/xml file."""
import sys, glob
if len(sys.argv) != 3: sys.exit(__doc__)
dom, aff = sys.argv[1].rstrip('/'), sys.argv[2].replace('&', '&amp;') if False else sys.argv[2]
for f in glob.glob('*.html') + glob.glob('*.txt') + glob.glob('*.xml'):
    s = open(f, encoding='utf-8').read()
    s = s.replace('https://YOURDOMAIN.com', dom).replace('https://AFFILIATE-LINK-HERE', aff)
    open(f, 'w', encoding='utf-8').write(s)
print('done')