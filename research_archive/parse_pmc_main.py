import xml.etree.ElementTree as ET

tree = ET.parse('pmc8821033.xml')
root = tree.getroot()

print("TITLE:", "".join(root.find('.//article-title').itertext()))
print("\n--- ABSTRACT ---")
print("".join(root.find('.//abstract').itertext()))

print("\n--- SECTIONS ---")
for sec in root.findall('.//sec'):
    title = sec.find('title')
    title_text = "".join(title.itertext()) if title is not None else "No Title"
    print(title_text)

