import xml.etree.ElementTree as ET
import re

tree = ET.parse('pmc_article.xml')
root = tree.getroot()

text_content = ""
for elem in root.iter():
    if elem.tag in ['p', 'title', 'sec']:
        if elem.text:
            text_content += elem.text + " "
        for child in elem:
            if child.tail:
                text_content += child.tail + " "

with open("article_text.txt", "w") as f:
    f.write(text_content)

print(f"Article text saved. Total characters: {len(text_content)}")
