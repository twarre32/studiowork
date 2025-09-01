from supabase import create_client, Client

url: str = "https://eykddfrznmvimwhkeiap.supabase.co"
key: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImV5a2RkZnJ6bm12aW13aGtlaWFwIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTU3MTQ0MTUsImV4cCI6MjA3MTI5MDQxNX0.flVYtfAbJy0vcnrr5Q4GnJJtSJNHTI3bbbRBMhW8nEE"

supabase: Client = create_client(url, key)

# Example: select from a table
data = supabase.table("vintage_clothing").select("*").execute()
print(data.data)
