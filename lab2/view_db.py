from data_access_layer.app_storage import AppStorage

storage = AppStorage()
apps = storage.get_all_apps()

limit = 10

for app in apps:
    if limit >= 0:
        print(f"ID: {app.id}")
        print(f"  Name: {app.title}")
        print(f"  Category: {app.category}")
        print(f"  Developer: {app.developer}")
        print(f"  Rating: {app.rating}")
        print(f"  Download times: {app.downloads}")
        print("-" * 50)
        limit -= 1
