# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cybersecurity": 220,
    "Cloud Consulting": 200,
    "IT Support": 90
}

# TODO 2: Create customer dictionaries
customer1 = {
    "company_name": "ABC Corp",
    "contact_person": "John Smith",
    "email": "john@abccorp.com",
    "phone": "555-1234"
}

customer2 = {
    "company_name": "TechNova",
    "contact_person": "Maria Lopez",
    "email": "maria@technova.com",
    "phone": "555-5678"
}

customer3 = {
    "company_name": "Green Solutions",
    "contact_person": "David Kim",
    "email": "david@greensolutions.com",
    "phone": "555-2468"
}

customer4 = {
    "company_name": "NextGen Systems",
    "contact_person": "Sarah Lee",
    "email": "sarah@nextgen.com",
    "phone": "555-1357"
}

# TODO 3: Create a master customers dictionary
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}

# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)

for cid, info in customers.items():
    print(f"Customer ID: {cid}")
    for key, value in info.items():
        print(f"{key}: {value}")
    print()

# TODO 5: Look up specific customers
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer not found")

print("\nCustomer Lookups:")
print("-" * 60)
print("C002 Info:", c002_info)
print("C003 Contact Person:", c003_contact)
print("C999 Lookup:", c999_info)

# TODO 6: Update customer information
customers["C001"]["phone"] = "555-9999"
customers["C002"]["industry"] = "Technology"

print("\nUpdating Customer Information:")
print("-" * 60)
print("Updated C001:", customers["C001"])
print("Updated C002:", customers["C002"])

# TODO 7: Create project dictionaries
project1 = {"name": "Website Redesign", "service": "Web Development", "hours": 120, "budget": 18000}
project2 = {"name": "Sales Data Insights", "service": "Data Analysis", "hours": 80, "budget": 14000}
project3 = {"name": "Security Audit", "service": "Cybersecurity", "hours": 60, "budget": 13200}
project4 = {"name": "Cloud Migration", "service": "Cloud Consulting", "hours": 100, "budget": 20000}
project5 = {"name": "Tech Support Setup", "service": "IT Support", "hours": 50, "budget": 4500}

projects = {
    "C001": [project1, project2],
    "C002": [project3],
    "C003": [project4],
    "C004": [project5]
}

print("\nProject Information:")
print("-" * 60)

for cid, proj_list in projects.items():
    print(f"Customer {cid}:")
    for proj in proj_list:
        print(proj)

# TODO 8: Calculate project costs
print("\nProject Cost Calculations:")
print("-" * 60)

for cid, proj_list in projects.items():
    for proj in proj_list:
        rate = services[proj["service"]]
        cost = rate * proj["hours"]
        print(f"{proj['name']} - Cost: ${cost}")

# TODO 9: Customer statistics using dictionary methods
print("\nCustomer Statistics:")
print("-" * 60)

print("Customer IDs:", list(customers.keys()))
print("Customer Companies:", [c["company_name"] for c in customers.values()])
print("Total Customers:", len(customers))

# TODO 10: Service usage analysis
service_counts = {}

for proj_list in projects.values():
    for proj in proj_list:
        service = proj["service"]
        service_counts[service] = service_counts.get(service, 0) + 1

print("\nService Usage Analysis:")
print("-" * 60)
print(service_counts)

# TODO 11: Financial aggregations
all_projects = [proj for plist in projects.values() for proj in plist]

total_hours = sum(p["hours"] for p in all_projects)
total_budget = sum(p["budget"] for p in all_projects)
avg_budget = total_budget / len(all_projects)

max_budget = max(p["budget"] for p in all_projects)
min_budget = min(p["budget"] for p in all_projects)

print("\nFinancial Summary:")
print("-" * 60)
print("Total Hours:", total_hours)
print("Total Budget:", total_budget)
print("Average Budget:", avg_budget)
print("Highest Budget:", max_budget)
print("Lowest Budget:", min_budget)

# TODO 12: Customer summary report
print("\nCustomer Summary Report:")
print("-" * 60)

for cid, info in customers.items():
    cust_projects = projects.get(cid, [])
    hours = sum(p["hours"] for p in cust_projects)
    budget = sum(p["budget"] for p in cust_projects)

    print(f"{info['company_name']} ({cid})")
    print("Projects:", len(cust_projects))
    print("Total Hours:", hours)
    print("Total Budget:", budget)
    print()

# TODO 13: Rate adjustments using dictionary comprehension
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

print("\nAdjusted Service Rates (10% increase):")
print("-" * 60)
print(adjusted_rates)

# TODO 14: Filter customers using dictionary comprehension
active_customers = {cid: cust for cid, cust in customers.items() if cid in projects}

print("\nActive Customers (with projects):")
print("-" * 60)
print(active_customers)

# TODO 15: Create project summaries using dictionary comprehension
customer_budgets = {cid: sum(p["budget"] for p in proj_list) for cid, proj_list in projects.items()}

print("\nCustomer Budget Totals:")
print("-" * 60)
print(customer_budgets)

# TODO 16: Service pricing tiers using dictionary comprehension
service_tiers = {
    service: "Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic"
    for service, rate in services.items()
}

print("\nService Pricing Tiers:")
print("-" * 60)
print(service_tiers)

# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required = ["company_name", "contact_person", "email", "phone"]
    for field in required:
        if field not in customer_dict:
            return False
    return True

print("\nCustomer Validation:")
print("-" * 60)

for cid, cust in customers.items():
    print(cid, validate_customer(cust))

# TODO 18: Project status tracking
statuses = ["active", "completed", "pending"]
i = 0

for proj_list in projects.values():
    for proj in proj_list:
        proj["status"] = statuses[i % 3]
        i += 1

status_counts = {}

for proj_list in projects.values():
    for proj in proj_list:
        status = proj["status"]
        status_counts[status] = status_counts.get(status, 0) + 1

print("\nProject Status Summary:")
print("-" * 60)
print(status_counts)

# TODO 19: Budget analysis function
def analyze_customer_budgets(projects_dict):
    results = {}

    for cid, proj_list in projects_dict.items():
        total = sum(p["budget"] for p in proj_list)
        count = len(proj_list)
        average = total / count if count > 0 else 0

        results[cid] = {
            "total": total,
            "average": average,
            "count": count
        }

    return results

print("\nDetailed Budget Analysis:")
print("-" * 60)

budget_analysis = analyze_customer_budgets(projects)
print(budget_analysis)

# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):

    used_services = set()

    for proj in projects.get(customer_id, []):
        used_services.add(proj["service"])

    recommendations = []

    for service in services.keys():
        if service not in used_services:
            recommendations.append(service)

    return recommendations

print("\nService Recommendations:")
print("-" * 60)

for cid in customers.keys():
    rec = recommend_services(cid, customers, projects, services)
    print(cid, "recommended services:", rec)