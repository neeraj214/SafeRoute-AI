def send_push_notification(token: str, title: str, body: str):
    # In a real app, use firebase-admin SDK
    # import firebase_admin
    # from firebase_admin import messaging
    
    print(f"--- MOCK PUSH NOTIFICATION ---")
    print(f"To: {token}")
    print(f"Title: {title}")
    print(f"Body: {body}")
    print(f"------------------------------")
    return True
