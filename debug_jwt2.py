import requests
import json
import random

# Test JWT token issue with random user
base_url = "https://cyber-wise-learn.preview.emergentagent.com/api"

# Generate random user
rand_id = random.randint(10000, 99999)

# 1. Register user
print("1. Testing registration...")
reg_data = {
    "username": f"debuguser{rand_id}",
    "email": f"debug{rand_id}@test.com", 
    "password": "TestPass123!"
}

response = requests.post(f"{base_url}/auth/register", json=reg_data)
print(f"Registration status: {response.status_code}")
if response.status_code == 200:
    reg_response = response.json()
    print(f"Token received: {reg_response.get('access_token', 'NO TOKEN')[:50]}...")
    token = reg_response.get('access_token')
    
    # 2. Test protected endpoint with token
    print(f"\n2. Testing protected endpoint with token...")
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    me_response = requests.get(f"{base_url}/auth/me", headers=headers)
    print(f"Auth/me status: {me_response.status_code}")
    if me_response.status_code == 200:
        print(f"Auth/me success: {me_response.json()}")
    else:
        print(f"Auth/me error: {me_response.text}")
        
    # Also test a different protected endpoint
    stats_response = requests.get(f"{base_url}/user/stats", headers=headers) 
    print(f"User stats status: {stats_response.status_code}")
    if stats_response.status_code == 200:
        print(f"User stats success: {stats_response.json()}")
    else:
        print(f"User stats error: {stats_response.text}")
else:
    print(f"Registration failed: {response.text}")