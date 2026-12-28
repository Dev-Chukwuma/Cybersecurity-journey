# Module 16 — Process and Command-Line Analysis

## Objective

Analyze process creation events in Splunk: process creation, command-line arguments, parent and child processes, suspicious processes, and script execution. The practice data is a 13-event lab file I wrote myself, process_lab.csv, with timestamp, host, user, parent_process, process, and command_line fields. It mimics process creation records from two workstations. It is a simulated log, not data from a real system, and every command in it is only a line of text in the file. The encoded string in it decodes to a harmless message.

This module completes Phase 3 of the roadmap, Security Log Analysis.

## Why Process Events Matter

A process creation event shows what ran, how it was started, and what started it. On Windows, these events are recorded as Event ID 4688 when Audit Process Creation is switched on, and by tools such as Sysmon as Event ID 1. This connects to Module 13, where the absence of 4688 events showed that auditing was off by default. Without process creation logging, an analyst cannot see any of what follows in this module.

## How to Read the Events

Each event reads as a sentence: this parent started this child with these arguments. Normal sentences are boring, such as the file explorer starting a browser or a spreadsheet. The strange ones are where an investigation starts. The parent process is often more telling than the process itself. An office document starting a command shell is not normal behavior.

## Getting the Data In

I uploaded the file through Add Data. Splunk chose the csv source type automatically and extracted all six columns as fields. A count over the file's source returned 13 events, matching the file.

## Process Creation, Command Lines, and Parent and Child Processes

I ran three searches:

- Counting events by host and user returned two rows: WS-01 with the user john at 10 events, and WS-02 with the user mary at 3.
- Filtering for events whose parent was an office program returned one row. At 08:16:02, the word processor started the command shell, with a command line that launched PowerShell using an encoded command, a hidden window, and no profile.
- Searching one host over a three-minute window and sorting by time returned seven rows, which tell the whole story in order, from the word processor at 08:15:44 down to the downloaded file running at 08:17:05.

## The Sequence on One Host

In time order, the seven events on WS-01 were:

- The word processor opened a document with macros enabled.
- The word processor started the command shell, 18 seconds later.
- The command shell started PowerShell with encoded, hidden, no-profile flags.
- PowerShell ran a user identity check.
- PowerShell ran a command listing domain users.
- PowerShell started a built-in Windows certificate utility with arguments that download a file from an external address into a public folder that any user can write to.
- The downloaded file ran.

Elapsed time from opening the document to running the downloaded file: 81 seconds.

The pattern in plain terms: an initial foothold through a document, a hidden and encoded script, discovery commands to learn who the account is and what the network looks like, a trusted system tool used to fetch a file, and then execution of that file. Using a legitimate built-in tool for the download is a technique known as living off the land, and it matters because the tool itself is not flagged as malware.

## Suspicious Processes and Script Execution

PowerShell is the usual place to look for script execution. Three flags raise concern together: an encoded command, so the contents cannot be read at a glance, a hidden window, so the user sees nothing, and skipping the user profile. Legitimate scripts rarely need all three.

I compared the two PowerShell events with an eval that labels each one for encoded and hidden. Results:

- The event on WS-01 was started by the command shell, was encoded, and was hidden.
- The event on WS-02 was started by the file explorer, ran a script file with a readable path, and was neither encoded nor hidden.

I also pulled out the discovery and download tools, which returned three rows in time order: the identity check, the domain user listing, and the certificate utility download. A search for command lines that mention the public folder returned two rows, the download and the execution.

## Why the Backup Script Is Not Suspicious

The second PowerShell event lacks every sign that marks the first one. Its parent is the file explorer, not an office program or a command shell. The command line is a plain script argument with a readable path in a scripts folder. There is no encoding and no hidden window. It ran on a different host, under a different user, at an ordinary time of day. It looks routine, though context makes the final call, so the next step would be to confirm that someone put that script there on purpose.

Knowing what normal looks like is what makes the abnormal one obvious.

## Key Takeaways

- Read each process event as a sentence: parent, child, arguments.
- The parent is often more revealing than the process itself. An office program starting a command shell is a strong signal.
- Encoded, hidden, and no-profile flags together on PowerShell are a red flag.
- Reading one host's events in time order turns separate rows into a story.
- Legitimate built-in tools can be used to download files, so judge the context, not the tool name.
- Process creation logging must be switched on, or none of this is visible.

## Next Module

Module 17 — Brute-Force Detection, the start of Phase 4, Threat Detection: building a detection for repeated authentication failures from a single source in a short period of time.
