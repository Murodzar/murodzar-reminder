# Vaqtinchalik sinov: bot kaliti bazani o'qiy oladimi. Telegramga hech narsa yubormaydi, ma'lumotni chiqarmaydi.
import json, os, sys, urllib.request, urllib.error
url, key = os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"]
tur = "maxfiy" if key.startswith("sb_secret_") else "ochiq" if key.startswith("sb_publishable_") else "boshqa"
print("kalit turi:", tur, "| chetida bo'sh joy:", key != key.strip())
ok = tur == "maxfiy" and key == key.strip()
for t in ["orders", "remont", "xarid", "qarz", "catalog", "notes"]:
    req = urllib.request.Request(f"{url}/rest/v1/{t}?select=id&limit=1",
                                 headers={"apikey": key, "Authorization": f"Bearer {key}"}) if key == key.strip() else None
    try:
        r = urllib.request.urlopen(req)
        print(t, r.status, "qator bor" if json.loads(r.read().decode()) else "bo'sh")
    except urllib.error.HTTPError as e:
        ok = False; print(t, e.code)
    except Exception as e:
        ok = False; print(t, type(e).__name__)
sys.exit(0 if ok else 1)
