import json, csv, os, sys
from datetime import datetime

# Lead categories for Melbourne tradie services
LEAD_CATEGORIES = {
    "builders": {
        "keywords": ["home builders melbourne", "building contractors melbourne"],
        "target_suburbs": ["Glen Waverley", "Mount Waverley", "Wheelers Hill", "Burwood", "Box Hill", "Doncaster", "Balwyn", "Camberwell", "Malvern", "Ashwood", "Chadstone", "Clayton", "Oakleigh", "Springvale", "Mulgrave", "Rowville", "Notting Hill"]
    },
    "real_estate": {
        "keywords": ["real estate agents eastern suburbs melbourne"],
        "target_suburbs": ["Glen Waverley", "Mount Waverley", "Wheelers Hill", "Surrey Hills", "Canterbury", "Balwyn", "Kew", "Hawthorn", "Camberwell"]
    },
    "property_developers": {
        "keywords": ["property developers melbourne", "townhouse builders melbourne"],
        "target_suburbs": ["Glen Waverley", "Box Hill", "Doncaster", "Burwood", "Mount Waverley"]
    }
}

def init_db():
    db_path = os.path.expanduser("~/business/leads/data/leads.json")
    if not os.path.exists(db_path):
        with open(db_path, "w") as f:
            json.dump({"leads": [], "campaigns": []}, f)
    return db_path

def add_lead(name, phone, email, category, suburb, source, notes=""):
    db_path = init_db()
    with open(db_path, "r") as f:
        data = json.load(f)
    
    lead = {
        "id": f"LEAD-{datetime.now().strftime('%Y%m%d')}-{len(data['leads'])+1:03d}",
        "name": name,
        "phone": phone,
        "email": email,
        "category": category,
        "suburb": suburb,
        "source": source,
        "notes": notes,
        "contacted": False,
        "response": None,
        "created": datetime.now().isoformat()
    }
    data["leads"].append(lead)
    with open(db_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"✓ Lead added: {name} ({category} - {suburb})")
    return lead["id"]

def list_leads(category=None):
    db_path = init_db()
    with open(db_path, "r") as f:
        data = json.load(f)
    leads = data["leads"]
    if category:
        leads = [l for l in leads if l["category"] == category]
    
    print(f"\n{'='*60}")
    print(f"LEADS {' - ' + category.upper() if category else ''}")
    print(f"{'='*60}")
    for l in leads:
        contacted = "✅" if l["contacted"] else "⬜"
        response = f" → {l['response']}" if l["response"] else ""
        print(f"{contacted} {l['name']:25s} | {str(l['phone']):15s} | {l['suburb']:20s}{response}")
    print(f"\nTotal: {len(leads)} leads")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "list":
            cat = sys.argv[2] if len(sys.argv) > 2 else None
            list_leads(cat)
        elif sys.argv[1] == "add":
            add_lead(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7])
        elif sys.argv[1] == "stats":
            list_leads()
    else:
        init_db()
        print("Lead gen system initialized at ~/business/leads/data/leads.json")
