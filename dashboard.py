import requests
import mysql.connector
from concurrent.futures import ThreadPoolExecutor
ABUSEIPDB_KEY = "" # <- Paste your abuseDB API key
OTX_KEY = "" # <- Paste your AlienWare OTX API key
db_user = ""  # <- Paste your database server username
db_password = "" # <- Paste your database server password
HOW_MANY = 1000
THREADS = 60



def get_bad_ips(): # WE GET SUS IP FROM ABUSEDB
    response = requests.get(
        "https://api.abuseipdb.com/api/v2/blacklist",
        headers={"Accept": "application/json", "Key": ABUSEIPDB_KEY},
        params={"limit": HOW_MANY},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["data"]


def analyze(ip): # OTX ANALYSE THE IP WE GOT
    version = "IPv6" if ":" in ip else "IPv4"
    try:
        response = requests.get(
            f"https://otx.alienvault.com/api/v1/indicators/{version}/{ip}/geo",
            headers={"X-OTX-API-KEY": OTX_KEY},
            timeout=30,
        )
        if response.status_code in (401, 403):
            raise SystemExit("OTX refused the request, check your OTX key.")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        return None

def loading_bar(done, total):
    length = 40                      # how long the bar is
    filled = done * length // total  # how much of it to fill
    bar = "█" * filled + "░" * (length - filled)
    print(f"\r[{bar}] {done}/{total}", end="", flush=True)
bad_ips = get_bad_ips()
print(f"Got {len(bad_ips)} IPs from AbuseIPDB")

db = mysql.connector.connect(
    host="localhost",
    user=db_user,
    password=db_password,
    database="threats",
)
cursor = db.cursor()
cursor.execute("DELETE FROM bad_ips")

successful = 0
executor = ThreadPoolExecutor(max_workers=THREADS)
ips = [item["ipAddress"] for item in bad_ips]
results = executor.map(analyze, ips)

for number, (item, geo) in enumerate(zip(bad_ips, results), start=1):
    ip = item["ipAddress"]

    if geo is None:
        geo = {}
    else:
        successful += 1

    country = item.get("countryCode") or geo.get("country_code") or None
    city = geo.get("city") or None
    latitude = geo.get("latitude")
    longitude = geo.get("longitude")

    cursor.execute(
        """INSERT IGNORE INTO bad_ips (ip_address, country, city, latitude, longitude)
           VALUES (%s, %s, %s, %s, %s)""",
        (ip, country, city, latitude, longitude),
    )
    loading_bar(number, len(bad_ips))
print()
if successful == 0:
    raise SystemExit("No IP could be analyzed, so the table was not changed.")

db.commit()
db.close()
print(f"Done! Saved {len(bad_ips)} IPs, {successful} analyzed by OTX")