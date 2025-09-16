import os
from mauth_client.requests_mauth import MAuth
from dotenv import load_dotenv
import requests
from playwright.sync_api import sync_playwright

# https://scrapfly.io/blog/answers/save-and-load-cookies-in-requests-python

# Load variables from .env file into the environment
load_dotenv()

private_key_path = os.getenv("PRIVATE_KEY_PATH")
try:
    with open(private_key_path, 'r') as key_file:
        private_key = key_file.read()
except FileNotFoundError:
    print(f"ERROR: Private key file not found at path: {private_key_path}")
    exit() # Exit the script if the key is not found

app_uuid = "d9c42918-4f10-4bfe-ae10-093d75c3b675" # interim lock 
cd_uuid = "c691188d-3efa-4219-bc45-a9828d08d5f6"
cds_uuid = "01b24a04-0dbe-4ae2-a038-ffff3d718d92" # Medidata Technical Services
user_uuid = "com:mdsol:users:99083301-df68-4277-aeda-a8e4890bbf43" # chomcheon@mdsol.com
ctr_uuid = "1bef01ea-dbf2-4e37-8a15-128ecf306042" # power user
study_uuid = "e71c4ee9-c0f7-4e83-bd83-08a9de7ff769" 
study_env_uuid = "e05cd777-012d-49da-9aeb-8d87b7822307" 
study_collection_uuid = "a1945678-7dec-44b3-ade3-e84e48c09c3f" 

pdfgen_url = "https://pdfgen-sandbox.imedidata.net"


url1 = (
    f"{pdfgen_url}/apps/pdfgen/main?c_selections="
    f"com:mdsol:client_divisions:{cd_uuid},"
    f"com:mdsol:client_division_schemes:{cds_uuid},"
    f"com:mdsol:studies:{study_uuid},"
    f"com:mdsol:study_environments:{study_env_uuid}"
)
url2 = f"https://pdfgen-sandbox.imedidata.net/apps/pdfgen/v1/pdfjobs?c_selections=com:mdsol:configuration_type_roles:{ctr_uuid},com:mdsol:study_collections:{study_collection_uuid},com:mdsol:client_divisions:{cds_uuid},com:mdsol:client_division_schemes:{cds_uuid},com:mdsol:studies:{study_uuid},com:mdsol:actions:pdfgen-study-environments,com:mdsol:study_environments:{study_env_uuid}&cds={cds_uuid}"

mauth = MAuth(app_uuid, private_key)

# Create a dummy request to generate the signature
req = requests.Request('GET', url1)
prepped = requests.Session().prepare_request(req)
mauth(prepped) # Apply the MAuth signature to the prepared request

# Now, grab all the headers from the prepared request
browser_headers = dict(prepped.headers) # Convert to a regular dict
browser_headers["Mcc-Impersonate"] = user_uuid # Add the impersonation header

# --- The rest of the script is the same ---

# --- 2. USE PLAYWRIGHT TO LOAD PAGE AND RUN JAVASCRIPT ---
with sync_playwright() as p:
    browser = p.chromium.launch()
    context = browser.new_context()
    page = context.new_page()

    page.set_extra_http_headers(browser_headers)

    print("Navigating to initial page with MAuth headers...")
    page.goto(url1, wait_until="networkidle")
    print("Page loaded and JavaScript executed.")

    # --- 3. EXTRACT COOKIES FROM THE BROWSER ---
    browser_cookies = {cookie['name']: cookie['value'] for cookie in context.cookies()}
    print(f"Extracted cookies from browser: {browser_cookies}")
    
    browser.close()

# --- 4. USE REQUESTS WITH MAUTH AND EXTRACTED COOKIES FOR FINAL CALL ---
with requests.Session() as s:
    s.auth = mauth
    s.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Mcc-Impersonate": user_uuid,
        "Referer": url1
    })
    
    s.cookies.update(browser_cookies)


    print("\n--- Final Request Headers ---")
    print(s.headers)
    print("--- Final Request Cookies ---")
    print(s.cookies.get_dict())

    print("\nMaking final API call with requests...")
    r = s.get(url2)
    print("\n ------ request")
    print(f"Method: {r.request.method}")
    print(f"URL: {r.request.url}")
    print("Headers")
    for key, value in r.request.headers.items():
        print(f"{key}:{value}")


    print("==========================================status code 2")
    print(r.status_code)
    print("==========================================text 2")
    print(r.text)