
# Authentication Logs in Splunk

## Overview

Authentication logs are records generated whenever a user or system attempts to access a computer, network, application, or other digital resource.

In this chapter, I explored how authentication logs work in Splunk, how to identify successful and failed login attempts, and how security analysts use these events to monitor user activities and detect suspicious authentication behaviour.

## Learning Objectives

- Understand authentication logs and their importance in cybersecurity.
- Identify successful and failed authentication attempts.
- Understand Windows authentication Event IDs.
- Search and analyze authentication events using Splunk SPL.
- Identify suspicious login activities.
- Understand how authentication logs support SOC investigations.

## Important Windows Authentication Event IDs

| Event ID | Description |
|---|---|
| 4624 | Successful logon |
| 4625 | Failed logon |
| 4634 | Account logged off |
| 4647 | User initiated logoff |
| 4648 | Logon using explicit credentials |
| 4672 | Special privileges assigned to a new logon |
| 4771 | Kerberos pre-authentication failed |
| 4776 | Credential validation |

## Practical Splunk Searches

### 1. Search for Successful Logins

```spl
index=windows EventCode=4624
```

### 2. Search for Failed Logins

```spl
index=windows EventCode=4625
```

### 3. Search for Successful and Failed Logins

```spl
index=windows (EventCode=4624 OR EventCode=4625)
```

### 4. Count Failed Login Attempts by Account

```spl
index=windows EventCode=4625
| stats count by Account_Name
| sort - count
```

## Security Investigation

Authentication logs can help security analysts investigate:

- Repeated failed login attempts.
- Possible brute-force activities.
- Successful logins following multiple failures.
- Unusual login times.
- Authentication from unfamiliar IP addresses.
- Suspicious access involving privileged accounts.

## Key Takeaways

- Authentication logs provide visibility into user access activities.
- Event ID 4624 represents successful logons.
- Event ID 4625 represents failed logons.
- Splunk SPL makes it easier to search, filter, and analyze authentication events.
- Authentication monitoring is an important part of Security Operations Centre (SOC) operations.

## Next 

Windows Security Logs
