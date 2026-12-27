# Vaqtinchalik sinov: token qaysi botniki. Hech kimga xabar yubormaydi.
import hashlib, json, os, urllib.request
tok = os.environ["BOT_TOKEN"].strip()
print("NATIJA ilovadagi token bilan bir xil:", hashlib.sha256(tok.encode()).hexdigest() == "d62824c5792b8a495b49b66f064c22e894a70269fd49e7fbeda1e70e5bbdf90b")
for m, maydon in (("getMe", ("username", "first_name")), ("getWebhookInfo", ("pending_update_count",))):
    try:
        r = json.loads(urllib.request.urlopen(f"https://api.telegram.org/bot{tok}/{m}").read().decode())["result"]
        print("NATIJA", m, {k: r.get(k) for k in maydon}, "webhook bor" if r.get("url") else "")
    except Exception as e:
        print("NATIJA", m, type(e).__name__)
