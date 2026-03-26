import urllib.request
import urllib.error

pmcid = "PMC8821033"
url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"

try:
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req) as response:
        xml_data = response.read().decode('utf-8')
        with open('paper.xml', 'w') as f:
            f.write(xml_data)
        print("Downloaded full text.")
except urllib.error.URLError as e:
    print("Error:", e)
