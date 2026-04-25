import requests
import time
import random

API_URL = "http://localhost:8000/api/v1/transaction"

def send_mock_transaction():
    handles = ["rahul@upi", "priya@okaxis", "amit@ybl", "sneha@okhdfc"]
    merchants = ["ELECTRONICS", "CRYPTO", "GROCERY", "BETTING", "ENTERTAINMENT"]
    
    payload = {
        "sender_handle": random.choice(handles),
        "receiver_handle": "crypto_exchange_global",
        "amount": random.uniform(500, 75000),
        "device_id": f"device_{random.randint(100, 999)}",
        "location_coords": f"{random.uniform(18.9, 19.1)},{random.uniform(72.8, 73.0)}",
        "merchant_category": random.choice(merchants),
        "transaction_type": random.choice(["PAYMENT", "PAYMENT", "PAYMENT", "COLLECT"])
    }
    
    print(f"🚀 Sending transaction: {payload['sender_handle']} -> {payload['amount']} to {payload['merchant_category']}...")
    
    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code == 200:
            res_data = response.json()
            print(f"✅ Analysis Complete!")
            print(f"   - TXN ID: {res_data['txn_id']}")
            print(f"   - Score: {res_data['risk_score']}")
            print(f"   - Status: {res_data['status']}")
            print(f"   - Explanation: {res_data['explanation']}")
        else:
            print(f"❌ Error: {response.status_code}")
    except Exception as e:
        print(f"❌ Connection Failed: {e}")

if __name__ == "__main__":
    while True:
        send_mock_transaction()
        time.sleep(3)
