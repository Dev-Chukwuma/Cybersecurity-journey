# Module 13 — Windows Security Logs

## Objective

Move from lab files to real Windows security data: collect the Security event log from my own computer into Splunk, and learn the Event IDs that matter for authentication, account activity, privileges, and process creation. Screenshots in this module are blurred where they show real account or computer names.

## How the Data Gets In

Windows security events were collected through a local event log input, found under Settings, then Data inputs, then Local event log collection. The events arrive with the source type WinEventLog:Security and are stored in the main index. Earlier in the roadmap, Splunk's own license usage records already listed this source type, which was the first hint that the data was being collected.

## Event IDs

Windows labels every security event with a number. In Splunk this is the EventCode field. The ones used most in security analysis:

- 4624: a successful logon.
- 4625: a failed logon.
- 4672: special privileges were assigned to a new logon. This usually means an administrator-level session.
- 4688: a new process was created. This only appears when process creation auditing is switched on.
- 4720: a user account was created.

## Search 1: What Is My Machine Producing?

I searched the Security source type over the last 24 hours, counted events by EventCode, and sorted by count with the largest first. The search returned events, which confirmed that Windows security logging was flowing into Splunk.

Why this search comes first: before investigating anything, an analyst needs to know which Event IDs exist in the data and how common each one is. Common codes are the background. Rare codes are often where the interesting activity is.

## Search 2: Successful and Failed Logons

I limited the search to Event IDs 4624 and 4625 and counted by Event ID. These two codes are the core of authentication analysis.

How to read the result:

- A high count of 4624 is normal, because Windows records a successful logon every time a session or service signs in, not only when a person types a password.
- A missing 4625 is a result, not a problem with the search. It means there were no failed logons in that window.
- A burst of 4625 events from one source, followed by a 4624, is the pattern an account-compromise investigation looks for.

## Reading a Logon Event

I opened a 4624 event from the Events tab and looked at the fields in the sidebar. Fields worth knowing in a logon event:

- The account name tells you who logged on.
- The logon type tells you how. Type 2 is an interactive logon at the keyboard, type 3 is a network logon, type 5 is a service, and type 7 is an unlock of a locked session.
- The workstation or source address tells you where the logon came from.

## What a Missing Event ID Can Tell You

Process creation events (4688) are not logged unless Audit Process Creation is enabled in Windows. If they are missing, that usually means auditing is off, which is a real visibility gap: without it, an analyst cannot see which programs ran on the machine. The later module on process and command-line analysis depends on enabling it in a controlled lab setting.

## Privacy Note

Windows security logs contain real account names and computer names. Every screenshot in this module has these blurred before being shared.

## Key Takeaways

- The Event ID is the first thing to read in a Windows security event.
- 4624 and 4625 are the core of authentication analysis, and 4672 marks privileged sessions.
- A missing Event ID can be as informative as a present one.
- Process creation (4688) needs auditing switched on, or it is invisible.
- Real logs hold real names, so blur them before sharing.

## Next Module

Module 14 — Linux Security Logs: SSH authentication, failed login attempts, successful logins, user activity, and authentication failures.
