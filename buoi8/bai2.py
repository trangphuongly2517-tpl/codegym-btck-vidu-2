campaign_data = [
    ["alice@gmail.com", True, False],
    ["bob@yahoo.com", True, True],
    ["charlie@outlook.com", False, False],
    ["diana@gmail.com", True, False],
    ["eric@yahoo.com", False, False],
    ["fiona@gmail.com", True, True],
]

total_sent = len(campaign_data)

opened_count = 0
clicked_count = 0

domain_opened = {}   

for email, opened, clicked in campaign_data:
    if opened:
        opened_count += 1
        domain = email.split("@")[1]  
        domain_opened[domain] = domain_opened.get(domain, 0) + 1

    if clicked:
        clicked_count += 1

opened_rate = (opened_count / total_sent) * 100
clicked_rate = (clicked_count / total_sent) * 100

max_domain = None
max_opened = 0
for domain, count in domain_opened.items():
    if count > max_opened:
        max_opened = count
        max_domain = domain

print("=== Campaign Report ===")
print(f"Total sent: {total_sent}")
print(f"Opened: {opened_count} ({opened_rate:.2f}%)")
print(f"Clicked: {clicked_count} ({clicked_rate:.2f}%)")
print(f"Top domain opened: {max_domain} ({max_opened})")
