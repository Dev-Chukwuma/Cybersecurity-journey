# Module 15 — Web and Network Logs

## Objective

Analyze web server logs in Splunk: HTTP requests, source IPs, status codes, user agents, suspicious requests, and network activity. The practice data is a 14-line lab access log I wrote myself, web_access.log, in the standard combined web server format. It is a simulated log, not data from a real server.

## Reading a Web Log Line

A web server writes one line per request. The parts used most in investigations:

- Client IP: who made the request.
- Method and path: what they asked for. GET reads a page, and POST sends data to the server.
- Status code: how the server answered. 200 means OK, 302 is a redirect, 404 means the path was not found, and 500 means a server error.
- User agent: the software that made the request. Browsers identify as Mozilla, and attack tools often name themselves.
- Bytes: the size of the response.

## Getting the Data In

I uploaded the file through Add Data. Splunk chose the access_combined source type automatically, which extracts the web fields without any regular expressions. The fields I used were clientip, method, status, useragent, uri, and bytes. A count over the file's source returned 14 events, matching the file.

## HTTP Requests, Source IPs, and Status Codes

I counted events by status, by client IP, and by method. Results:

- Status codes: 200 with 6 events, 404 with 5, 500 with 2, and 302 with 1.
- Source IPs: 198.51.100.7 on top with 5 requests, 192.168.1.20 and 203.0.113.9 with 3 each, 192.168.1.44 with 2, and 192.168.1.31 with 1.
- Methods: GET with 13 and POST with 1.

All five 404 responses came from one address, 198.51.100.7. Five different paths, including an admin page, a login script, an environment file, a database admin page, and a backup archive, were requested within about three seconds. A person browsing does not do that. A scanner probing for common paths does.

## User Agents and Suspicious Requests

I counted events by user agent and source IP, then looked only at 404 and 500 responses grouped by IP, status, and user agent. Results:

- 198.51.100.7: five 404 responses, with the user agent Nikto. Nikto is a web server vulnerability scanner that tries a large list of common paths to find exposed pages and files.
- 203.0.113.9: two 500 responses, with the user agent sqlmap. Sqlmap is a tool that automates SQL injection, sending malicious input to a URL to try to reach the database behind it.

The two attacks mean different things, and the status code is what shows it:

- A 404 means the probe missed. The scanner found nothing at any of the five paths.
- A 500 means the malicious input reached the application and broke something. The sqlmap requests returned a 200 for the normal request, then 500 errors for the injection payloads. That pattern is the one that needs follow-up, because it shows the application did not handle the input safely.

## Network Activity

I summed the bytes sent to each client IP and sorted descending. Results:

- 192.168.1.20: 21720 bytes
- 203.0.113.9: 10348 bytes
- 192.168.1.44: 9100 bytes
- 192.168.1.31: 5120 bytes
- 198.51.100.7: 2560 bytes

The biggest receiver was a normal internal user browsing the site. Both attackers received the least data. Volume alone would have pointed the wrong way here. The status code and user agent are what identified the suspicious traffic.

## Correlating Across Sources

In my lab datasets, the same external address that attacked the web application also appears in the authentication logs from earlier modules. That is by design in my lab scenario, but it shows why correlating across sources matters. A web log alone shows a scan, and an authentication log alone shows failed logins. Together they point to one actor working through multiple doors.

## Key Takeaways

- Status codes separate normal traffic from probing: a burst of 404s is a scan, and a 500 on odd input means the input got through.
- A user agent that names an attack tool is a strong signal, but it can be faked, so confirm it with behavior.
- Byte volume alone can mislead. Attackers often receive the least data.
- Group by IP, status, and user agent together to see who did what and how the server answered.
- The same address showing up in several log sources is a lead worth following.

## Next Module

Module 16 — Process and Command-Line Analysis: process creation, command-line arguments, parent and child processes, suspicious processes, and script execution.
