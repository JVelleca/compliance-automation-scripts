#!/usr/bin/env python3
import json
import subprocess

def get_password_policy():
    cmd = ["sudo", "grep", "-E", "^(PASS_MAX_DAYS|PASS_MIN_DAYS|PASS_MIN_LEN|PASS_WARN_AGE)", "/etc/login.defs"]
    output = subprocess.check_output(cmd).decode().strip().split("\n")
    policy = {}
    for line in output:
        key, value = line.split()
        policy[key] = value
    return policy

def evaluate_policy(policy):
    findings = []

    if int(policy.get("PASS_MIN_LEN", 0)) < 12:
        findings.append("Password length < 12")

    if int(policy.get("PASS_MAX_DAYS", 999)) > 90:
        findings.append("Password expiration > 90 days")

    if int(policy.get("PASS_WARN_AGE", 0)) < 7:
        findings.append("Password warning age < 7 days")

    return findings

if __name__ == "__main__":
    policy = get_password_policy()
    findings = evaluate_policy(policy)

    result = {
        "policy": policy,
        "findings": findings,
        "status": "FAIL" if findings else "PASS"
    }

    print(json.dumps(result, indent=4))
