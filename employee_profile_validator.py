email = "alice.johnson@company.com"
print(f'Email: {email}')

at_position = email.find('@')
print(f'Position of @: {at_position}')

username = email[:at_position]
print(f'Username: {username}')

has_at = '@' in email
print(f'Has @ symbol: {has_at}')

has_com = '.com' in email
print(f'Has .com: {has_com}')

messy_name = ' jOhN micHAeL  '
print(f'Original Name: {messy_name}')

clean_name = messy_name.strip().title()
print(f'Cleaned Name: {clean_name}')

messy_email = '  JOHN.MICHAEL@COMPANY.COM  '
clean_email = messy_email.strip().lower()

print(f'Original Email: {messy_email}')
print(f'Cleaned Email: {clean_email}')

name_badge = clean_name.upper()
print(f'Name Badge: {name_badge}')

job_title = 'sOFTWARE ENGINEER'
clean_title = job_title.capitalize()

print(f'Job Title: {clean_title}')
