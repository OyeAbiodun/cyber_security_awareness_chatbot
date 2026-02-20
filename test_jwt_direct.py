#!/usr/bin/env python3
"""Test JWT token generation and validation directly"""

import sys
sys.path.append('/app/backend')

from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

SECRET_KEY = "your-secret-key-change-in-production-09876543210"
ALGORITHM = "HS256"

def test_jwt_workflow():
    print("Testing JWT token workflow...")
    
    # Create a token
    user_id = 2
    data = {"sub": user_id}
    expire = datetime.now(timezone.utc) + timedelta(minutes=60)
    data.update({"exp": expire})
    
    print(f"Creating token for user_id: {user_id}")
    token = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
    print(f"Generated token: {token[:50]}...")
    
    # Validate the token
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print(f"Token validation successful!")
        print(f"Payload: {payload}")
        user_id_from_token = payload.get("sub")
        print(f"User ID from token: {user_id_from_token}")
        return True
    except JWTError as e:
        print(f"Token validation failed: {e}")
        return False

if __name__ == "__main__":
    success = test_jwt_workflow()
    sys.exit(0 if success else 1)