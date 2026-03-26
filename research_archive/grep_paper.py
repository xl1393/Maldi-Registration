import xml.etree.ElementTree as ET
import re

tree = ET.parse('pmc8821033.xml')
root = tree.getroot()

text = "".join(root.itertext())

def extract_sentences(keyword):
    sentences = re.split(r'(?<=[.!?]) +', text)
    found = []
    for s in sentences:
        if keyword.lower() in s.lower():
            found.append(s)
    return found

print("\n--- MODALITIES ---")
for s in extract_sentences('modality'):
    if 'MSI' in s: print("-", s.strip())

print("\n--- REGISTRATION TARGETS ---")
for s in extract_sentences('histology')[:5]: print("-", s.strip())
for s in extract_sentences('MRI')[:5]: print("-", s.strip())
for s in extract_sentences('CT ')[:5]: print("-", s.strip())
for s in extract_sentences('atlas')[:5]: print("-", s.strip())

print("\n--- REGISTRATION METHODS ---")
for s in extract_sentences('rigid'): print("-", s.strip())
for s in extract_sentences('affine'): print("-", s.strip())
for s in extract_sentences('nonlinear'): print("-", s.strip())
for s in extract_sentences('elastic'): print("-", s.strip())
for s in extract_sentences('intensity'): print("-", s.strip())
for s in extract_sentences('feature'): print("-", s.strip())
for s in extract_sentences('deep learning'): print("-", s.strip())

print("\n--- SOFTWARE ---")
for s in extract_sentences('software'): print("-", s.strip())
for s in extract_sentences('elastix'): print("-", s.strip())
for s in extract_sentences('mevislab'): print("-", s.strip())
for s in extract_sentences('fsl'): print("-", s.strip())

print("\n--- ALLEN CCF . BRAIN ATLAS ---")
for s in extract_sentences('allen'): print("-", s.strip())
for s in extract_sentences('ccf'): print("-", s.strip())

print("\n--- STRENGTHS AND LIMITATIONS ---")
for s in extract_sentences('limitation'): print("-", s.strip())
for s in extract_sentences('strength'): print("-", s.strip())
for s in extract_sentences('challenge'): print("-", s.strip())

