from pymongo import MongoClient
uri = "mongodb+srv://tsanzhern_db_user:<db_password>@cluster0.y2nhs5j.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)