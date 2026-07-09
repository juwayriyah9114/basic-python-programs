import re
phone_regex=re.compile(r'\+\d{12}')
email_regex=re.compile(r'[a-zA-Z0-9]+@[a-zA-Z0-9]+\.[a-z|A-Z]{2,}')
with open('file.txt', 'r') as f:
    for line in f:
        phone_numbers=phone_regex.findall(line)
        email_addresses=email_regex.findall(line)
        if phone_numbers:
            print("Phone Numbers found:", phone_numbers)
        if email_addresses:
            print("Email Addresses found:", email_addresses)