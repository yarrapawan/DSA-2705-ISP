duties = {
    "IaaS": ["data", "application", "operating system"],
    "PaaS": ["data", "application"],
    "SaaS": ["data"],
}

model = input("Enter model (IaaS/PaaS/SaaS): ")
item = input("Enter item: ").lower()

if model in duties:
    print("Customer" if item in duties[model] else "Cloud provider")
else:
    print("Unknown model")
