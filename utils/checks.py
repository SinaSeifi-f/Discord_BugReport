import os
from dotenv import load_dotenv

load_dotenv()
DEVELOPER_ROLE_ID = int(os.getenv("DEVELOPER_ROLE_ID"))

def is_developer(user):
    return any(role.id == DEVELOPER_ROLE_ID for role in user.roles)
