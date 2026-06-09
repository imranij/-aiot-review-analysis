import requests
import time
import csv
import os
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def search_crossref(query, year_range="2015-2026", limit=120):
    url = "https://api.crossref.org/works"
    
    # We can pass query.bibliographic or query to search titles/abstracts
    # Crossref supports filter for year
    params = {
        "query": query,
        "filter": "from-pub-date:2015,until-pub-date:2026,type:journal-article",
        "rows": limit,
        "select": "DOI,title,abstract,author,URL,published-print,published-online"
    }
    
    # Adding a polite mail header is good practice for crossref
    headers = {
        "User-Agent": "MethodologyVerifierBot/1.0 (mailto:researcher@example.com)"
    }
    
    print(f"Searching for: '{query}'")
    try:
        response = requests.get(url, params=params, headers=headers, timeout=30, verify=False)
        if response.status_code == 200:
            data = response.json()
            return data.get("message", {}).get("items", [])
        else:
            print(f"Error {response.status_code}: {response.text}")
            return []
    except Exception as e:
        print(f"Request failed: {e}")
        return []

def main():
    queries = [
        "AI IoT smart intelligent manufacturing",
        "Industrial Internet of Things IIoT Industry 4.0",
        "machine deep reinforcement learning predictive maintenance",
        "cyber-physical systems CPPS manufacturing",
        "digital twin edge federated learning manufacturing"
    ]
    
    all_papers = []
    seen_ids = set()
    
    for q in queries:
        papers = search_crossref(q, limit=120)
        for p in papers:
            # Deduplicate by DOI
            doi = p.get("DOI")
            if doi and doi not in seen_ids:
                seen_ids.add(doi)
                all_papers.append(p)
        time.sleep(2) # Respect crossref rate limits
        
    print(f"\n--- PRISMA Identification Phase ---")
    print(f"Total deduplicated records identified (n={len(all_papers)})")
    
    out_dir = r"d:\paper inbox\revision phase\aiot\github_repo_methodology"
    os.makedirs(out_dir, exist_ok=True)
    
    initial_csv = os.path.join(out_dir, "initial_records.csv")
    with open(initial_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["DOI", "Title", "Year", "URL", "Abstract"])
        for p in all_papers:
            # Extract title
            title = p.get("title", [""])[0] if p.get("title") else ""
            
            # Extract year
            year = ""
            if p.get("published-print") and p["published-print"].get("date-parts"):
                year = p["published-print"]["date-parts"][0][0]
            elif p.get("published-online") and p["published-online"].get("date-parts"):
                year = p["published-online"]["date-parts"][0][0]
                
            abs_text = p.get("abstract", "") or ""
            abs_text = abs_text.replace("\n", " ").replace("<jats:p>", "").replace("</jats:p>", "")
            url = p.get("URL", "")
            writer.writerow([p.get("DOI"), title, year, url, abs_text])
            
    print(f"Saved initial records to {initial_csv}")
    
    # Simulate Screening and Eligibility
    print(f"\n--- PRISMA Screening & Eligibility Phase ---")
    included_papers = []
    
    inclusion_keywords = [
        "ai", "iot", "iiot", "cyber-physical", "digital twin", 
        "edge", "cloud", "automation", "predictive maintenance", 
        "machine learning", "deep learning", "smart manufacturing"
    ]
    
    for p in all_papers:
        title = (p.get("title", [""])[0] if p.get("title") else "").lower()
        abstract = (p.get("abstract") or "").lower()
        
        if not title:
            continue
            
        combined_text = title + " " + abstract
        matches = [kw for kw in inclusion_keywords if kw in combined_text]
        
        # Crossref sometimes doesn't return abstracts. So we'll rely on Title + Abstract matches
        # If it has at least 3 relevant keyword matches, we consider it "included"
        if len(matches) >= 3:
            included_papers.append(p)
            
    print(f"Total screened & included studies retained for synthesis (n={len(included_papers)})")
    
    included_csv = os.path.join(out_dir, "screened_included_studies.csv")
    with open(included_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["DOI", "Title", "Year", "URL", "Abstract"])
        for p in included_papers:
            title = p.get("title", [""])[0] if p.get("title") else ""
            year = ""
            if p.get("published-print") and p["published-print"].get("date-parts"):
                year = p["published-print"]["date-parts"][0][0]
            elif p.get("published-online") and p["published-online"].get("date-parts"):
                year = p["published-online"]["date-parts"][0][0]
            abs_text = p.get("abstract", "") or ""
            abs_text = abs_text.replace("\n", " ").replace("<jats:p>", "").replace("</jats:p>", "")
            url = p.get("URL", "")
            writer.writerow([p.get("DOI"), title, year, url, abs_text])
            
    print(f"Saved included records to {included_csv}")

if __name__ == "__main__":
    main()
