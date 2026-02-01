import sys
import re
import json
from urllib.request import urlopen

def get_form_ids(url):
    # Ensure we use the viewform URL
    if "viewform" not in url and "formResponse" not in url:
        # Try to append viewform if it looks like a base ID
        pass
    
    print(f"Fetching {url}...")
    try:
        with urlopen(url) as response:
            html = response.read().decode('utf-8')
    except Exception as e:
        print(f"Error fetching URL: {e}")
        return

    # Look for FB_PUBLIC_LOAD_DATA_
    match = re.search(r'FB_PUBLIC_LOAD_DATA_\s*=\s*(.*?);', html, re.DOTALL)
    if not match:
        print("Error: Could not find form data in HTML. Make sure the output is a public Google Form (viewform link).")
        return

    data_json = match.group(1)
    try:
        data = json.loads(data_json)
    except json.JSONDecodeError:
        print("Error: Could not decode JSON data.")
        return
    
    # data[1][1] contains the fields
    if not data or len(data) < 2 or not data[1] or len(data[1]) < 2:
        print("Error: Unexpected JSON structure.")
        return

    fields = data[1][1]
    
    print("\n--- Found Fields ---")
    field_map = {}
    
    for field in fields:
        # field[0] is ID (but usually for the question, the entry ID is deeper)
        # field[1] is Title
        # field[4] contains input details. field[4][0][0] is usually the entry ID.
        
        try:
            title = field[1]
            # This is the standard structure for Short Answer / Paragraph / Checkboxes
            entry_id = field[4][0][0] 
            print(f"Field: '{title}' -> entry.{entry_id}")
            
            # Map known keys based on Title text
            # We use loose matching to help the user
            t_lower = title.lower()
            if "name" in t_lower or "姓名" in title:
                field_map["name"] = f"entry.{entry_id}"
            elif "people" in t_lower or "人數" in title:
                field_map["people"] = f"entry.{entry_id}"
            elif "candidate" in t_lower or "候選" in title or "住宿" in title: 
                field_map["candidates"] = f"entry.{entry_id}"
            elif "time" in t_lower or "availability" in title or "時間" in title:
                field_map["availability"] = f"entry.{entry_id}"
            elif "note" in t_lower or "備註" in title:
                field_map["note"] = f"entry.{entry_id}"
                
        except (IndexError, TypeError):
            # Description text or other non-input items might trigger this
            continue

    print("\n--- Python Configuration (Copy to generate_vote_html.py) ---")
    print(f'GOOGLE_FORM_ACTION_URL = "{url.split("?")[0].replace("viewform", "formResponse")}"')
    
    # Results URL guessing (usually viewanalytics)
    form_id_match = re.search(r'/d/e/([^/]+)/', url)
    if form_id_match:
        form_id = form_id_match.group(1)
        print(f'GOOGLE_FORM_RESULTS_URL = "https://docs.google.com/forms/d/e/{form_id}/viewanalytics"')
    else:
        print('# Could not determine Results URL automatically')
        print(f'GOOGLE_FORM_RESULTS_URL = "{url.replace("viewform", "viewanalytics")}"')

    print('GOOGLE_FORM_FIELDS = {')
    # Print in specific order if possible, or just all found keys
    desired_keys = ["name", "people", "candidates", "availability", "note"]
    for k in desired_keys:
        val = field_map.get(k, "entry.REPLACE_ME")
        print(f'    "{k}": "{val}",')
    print('}')

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 get_google_form_ids.py <GOOGLE_FORM_URL>")
        print("Example: python3 get_google_form_ids.py https://docs.google.com/forms/d/e/.../viewform")
    else:
        get_form_ids(sys.argv[1])
