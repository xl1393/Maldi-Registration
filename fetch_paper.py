import urllib.request
import json
import urllib.parse

# Search Europe PMC for the DOI or Title
query = urllib.parse.quote('ext_id:"S2667145X21000353" OR title:"An overview of image registration for aligning mass spectrometry imaging with clinically relevant imaging modalities"')
url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={query}&format=json&resultType=core"

req = urllib.request.Request(url)
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())
    results = data.get('resultList', {}).get('result', [])
    if results:
        res = results[0]
        print("Title:", res.get('title'))
        print("Authors:", res.get('authorString'))
        print("Journal:", res.get('journalTitle'))
        print("Year:", res.get('pubYear'))
        print("PMCID:", res.get('pmcid'))
        print("DOI:", res.get('doi'))
        print("Abstract:", res.get('abstractText'))
    else:
        print("No results found.")
