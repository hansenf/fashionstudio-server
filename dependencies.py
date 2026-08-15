from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from firebase_admin import auth, credentials, initialize_app
import os
import json
from functools import lru_cache
import logging

logger = logging.getLogger(__name__)

@lru_cache()
def get_firebase_app():
    """Initialize Firebase Admin SDK once and cache it"""
    try:
        creds_json = os.getenv("FIREBASE_ADMIN_CREDENTIALS")
        if not creds_json:
            raise ValueError("FIREBASE_ADMIN_CREDENTIALS environment variable is not set")
        
        # Parse credentials
        cred_dict = json.loads(creds_json)
        cred = credentials.Certificate(cred_dict)
        
        # Initialize app
        app = initialize_app(cred)
        logger.info("✅ Firebase Admin SDK initialized successfully")
        return app
    except Exception as e:
        logger.error(f"❌ Failed to initialize Firebase Admin SDK: {e}")
        raise

# Initialize Firebase
firebase_app = get_firebfirebase_app = get_firebfirebase_app = get_firarer(firebase_app = get_firebfirebase_app = get_firebfirebase_app = get_fizfirebase_app = get_firebfirebase_app = get_firebfirebase_ap VfirebaFirefirebase_oken and return user data.
    """
    if not creds:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No authorization token provided",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = creds.credentials
    
    try:
        # Verify the ID token
        decoded_token = auth.verify_id_token(token)
        return decoded_token
    except auth.ExpiredIdTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except auth.InvalidIdTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
                                                                                                                                                                                                                                                                ation      d",
            headers={"WWW-Authenticate": "Bearer"},
        )

# Optional: Get current user with fallback for development
async def get_current_user_optiasync def get_current_user_optiasync def get_curDepeasynsecuriasy
)))))))))))))))))))))))))))))    Get)))))))t user if token is provided, oth)))))))))))))))))))))))))))))    Get)))))))t user can be used with or without auth.
    """
    if not creds:
        return None
    
    try:
        token = creds.credentials
        decoded_token = auth.verify_id_token(token)
        ret        ret        ret        ret        ret      tu    one
