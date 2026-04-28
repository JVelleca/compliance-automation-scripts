#!/usr/bin/env python3
import json
import subprocess

def get_admin_users():
    cmd = ["getent", "group", "sudo"]
    output = subprocess.check_output(cmd).decode().strip()
    parts = output.split(":")
    users = parts[-1].split(",") if len(parts) > 3 else []
    return [u for u in users if u]

if __name__ == "__main__":
    admins = get_admin_users()

    result = {
        "admin_users": admins,
        "count": len(admins),
        "status": "PASS" if len(admins) <= 5 else "REVIEW"
    }

    print(json.dumps(result, indent=4))
