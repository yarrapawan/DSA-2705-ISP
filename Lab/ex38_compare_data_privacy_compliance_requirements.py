laws = {
    "GDPR": ("EU", "Consent, access, erasure"),
    "DPDP Act": ("India", "Consent, access, correction, erasure"),
    "CCPA": ("California", "Know, delete, opt out of sale"),
    "HIPAA": ("USA health data", "Privacy and security of health records"),
}

for law, (region, rule) in laws.items():
    print(law, "|", region, "|", rule)
