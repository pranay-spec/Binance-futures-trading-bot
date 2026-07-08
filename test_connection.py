from bot.client import get_client

try:
    client = get_client()

    server_time = client.futures_time()

    print("✅ Connected Successfully!")
    print(server_time)

except Exception as e:
    print("❌ Connection Failed")
    print(e)