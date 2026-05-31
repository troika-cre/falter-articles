import os
import re

SRC = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-de"
DST = "/Users/sss/radioactive/aider/pdfchipper/FALTER/falter-bg"

os.makedirs(DST, exist_ok=True)

GERM_TO_BG = {}
# Add from first script
exec(open('/Users/sss/radioactive/aider/pdfchipper/FALTER/gen_bg.py').read().split('GERM_TO_BG = {')[1].split('# Read all German files')[0].replace('GERM_TO_BG = ', 'GERM_TO_BG ='))
print("Loaded")
