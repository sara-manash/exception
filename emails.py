def get_domain(email):
    if "@" not in email:
        return None
    domen=email.split("@")[1]
    return domen.lower()
emails = ["aysel@gmail.com", "MURAD@Mail.ru", "leyla-gmail.com", "elvin@div.edu.az", "nigar@GMAIL.com"]
domains = set()
sehv_email=[]
gmail_emails=[]
for email in emails:
    domain = get_domain(email)
    if domain is None:
        sehv_email.append(email)
    else:
        domains.add(domain)
        if domain == "gmail.com":
            print(email)
            gmail_emails.append(email.lower())
