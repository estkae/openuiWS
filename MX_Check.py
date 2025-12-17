import dns.resolver

def check_mx_record(domain):
       try:
           mx_records = dns.resolver.resolve(domain, 'MX')
           return [str(x.exchange) for x in mx_records]
       except dns.resolver.NoAnswer:
           return []

   # Beispielnutzung
domain = "mail.winikerimmo.ch"
mx_records = check_mx_record(domain)
if mx_records:
    print(f"MX-Records für {domain}: {', '.join(mx_records)}")
else:
    print(f"Keine MX-Records für {domain} gefunden.")
    
#Result
#PS C:\...\openuiWS>python .\MX_Check.py        
#MX-Records für mail.aals.ch: aals.ch.   