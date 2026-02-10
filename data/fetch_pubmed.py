from Bio import Entrez
import pandas as pd
import time


Entrez.email = "itsaamirrazaofficial@gmail.com"


# -----------------------------------
# Configuration
# -----------------------------------
QUERY = "cancer genomics"
MAX_RESULTS = 100   
OUTPUT_FILE = "data/pubmed_real.csv"


# -----------------------------------
# Search PubMed
# -----------------------------------
handle = Entrez.esearch(
    db="pubmed",
    term=QUERY,
    retmax=MAX_RESULTS
)
record = Entrez.read(handle)
handle.close()

pmids = record["IdList"]
print(f"Fetched {len(pmids)} PubMed IDs")


# -----------------------------------
# Fetch abstracts
# -----------------------------------
titles = []
abstracts = []

for pmid in pmids:
    fetch = Entrez.efetch(
        db="pubmed",
        id=pmid,
        rettype="abstract",
        retmode="text"
    )
    text = fetch.read()
    fetch.close()

    
    lines = text.split("\n")
    title = lines[0] if len(lines) > 0 else ""
    abstract = " ".join(lines[1:]).strip()

    if len(abstract) > 100:   
        titles.append(title)
        abstracts.append(abstract)

    time.sleep(0.3)  


# -----------------------------------
# Save to CSV
# -----------------------------------
df = pd.DataFrame({
    "title": titles,
    "abstract": abstracts
})

df.to_csv(OUTPUT_FILE, index=False)
print(f"Saved {len(df)} records to {OUTPUT_FILE}")
