
user_attrs = {
    'username': 'johndoe',
    'email': 'johndoe@example.com',
    'first_name': 'John',
    'last_name': 'Doe',
    'phone_number': '+15551234567',
    'role': 'performer', 
    'is_active': True,
    'is_staff': False,
    'is_superuser': False,
    'password': 'change-me-123',
}

# instansace.username= validate_data.get('username', instance.username)
# instansace.email= validate_data.get('email', instance.email)        

print(user_attrs.values())

print(user_attrs.keys())

print(user_attrs.items())

for attr, value in user_attrs.items():
    print(f"Attribute: {attr}, Value: {value}")