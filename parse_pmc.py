import xml.etree.ElementTree as ET

tree = ET.parse('pmc8821033.xml')
root = tree.getroot()

text = "".join(root.itertext())
print("Total length:", len(text))

# Let's extract references that mention Allen or Atlas
refs = root.findall('.//ref')
print("Total refs:", len(refs))

for ref in refs:
    ref_text = "".join(ref.itertext())
    if 'Allen' in ref_text or 'atlas' in ref_text.lower() or 'brain' in ref_text.lower():
        print(ref.attrib.get('id'), ref_text.strip())

