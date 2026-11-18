
# Cybersecurity Investigation: Can Clicking a Like Button Trigger Malware?

## 1. Introduction

In cybersecurity, seemingly harmless user actions, such as clicking a Like button on a social media platform, can theoretically be abused as a trigger for malicious activity if the application or a component of the system contains a security vulnerability.

Normally, clicking a Like button simply sends a request to the application to register the user's interaction. However, attackers may attempt to exploit vulnerabilities in applications, browsers, WebView components or operating systems to cause unintended behavior.

This investigation explores how a user interaction triggers application behavior, how vulnerabilities may be abused, and how developers can prevent such attacks. It also involves practical, harmless simulations using HTML, CSS and JavaScript and examines a real vulnerability discovered by Microsoft in TikTok for Android.

## 2. Aim of the Investigation

The aim of this investigation is to understand how a simple user interaction, such as clicking a Like button, could theoretically be used as a trigger in a cybersecurity attack and to explore how web applications can prevent malicious code execution.

## 3. Objectives

- Understand how click events work in web applications.
- Investigate how user interactions can trigger application behavior.
- Understand the difference between a normal click event and a security exploit.
- Learn about Cross-Site Scripting (XSS).
- Simulate interaction-triggered behavior in a controlled environment.
- Compare vulnerable and secure methods of handling user input.
- Understand browser security, sandboxing and exploit chains.
- Examine a documented TikTok Android vulnerability discovered by Microsoft.
- Identify security measures developers can use to protect applications.

## 4. Tools and Technologies Used

- Visual Studio Code
- HTML5
- CSS3
- JavaScript
- Web browser
- Local testing environment

## 5. Theoretical Background

### 5.1 How a Like Button Normally Works

When a user clicks a Like button on a website, the browser generates a click event. JavaScript can listen for this event and execute a function in response.

For example, an application may update the Like counter, change the button's appearance or send a request to a server to save the user's preference.

The click itself does not install software. It normally triggers an operation that the application was programmed to perform.

### 5.2 How an Attacker Could Abuse an Interaction

An attacker may discover a vulnerability in a browser, application, WebView component or operating system.

If the vulnerability can be triggered through content or an interaction processed by the affected component, the attacker may attempt to exploit it to execute unauthorized code.

Depending on the vulnerability and the protections in place, the attack may require additional vulnerabilities or techniques to escape a sandbox or gain greater privileges.

A possible theoretical attack chain is:

1. An attacker identifies a vulnerable software component.
2. The attacker prepares specially crafted content or an interaction.
3. The victim's application processes the content or interaction.
4. A vulnerability is triggered.
5. Unauthorized code execution or another unintended action may occur.
6. The attacker may attempt to use the resulting access to achieve further objectives.

This is a theoretical attack chain. A click alone does not guarantee that any of these steps will succeed.

### 5.3 Important Cybersecurity Concepts

**Exploit:** A technique or piece of code that takes advantage of a software vulnerability.

**Exploit chain:** Multiple vulnerabilities or techniques combined to achieve an attack objective.

**Code execution:** The ability to cause a computer or software environment to execute instructions.

**Sandboxing:** A security mechanism that restricts software to an isolated environment to reduce the impact of malicious activity.

**Drive-by attack:** An attack in which visiting or interacting with a website may lead to exploitation or unwanted software delivery, sometimes without the user intentionally downloading a file.

**Clickjacking:** A technique that deceives a user into clicking an interface element they did not intend to interact with.

**Cross-Site Scripting (XSS):** A web security vulnerability in which malicious scripts can execute in a user's browser within the context of a vulnerable website.

**WebView:** An application component that allows an application to display web content inside the application itself.

**JavaScript bridge:** A mechanism through which JavaScript running within a WebView may communicate with application-level functionality, depending on how the bridge is configured.

## 6. Practical Experiment One: Like Button Security Simulation

### 6.1 Objective

To demonstrate how clicking a Like button triggers a sequence of JavaScript operations and how a user interaction can initiate multiple actions within an application.

### 6.2 Procedure

A local web interface was created using HTML and CSS. A Like button was added, and JavaScript was used to listen for click events.

When the button was clicked, the application updated the Like counter and displayed messages in a security log to represent the sequence of events.

The simulation did not exploit any vulnerability, download a file or install malware.

### 6.3 Observation

When the Like button was clicked:

1. The browser generated a click event.
2. JavaScript received the event through an event listener.
3. The application executed its event-handler function.
4. The Like counter was updated.
5. The security log displayed a sequence of simulated events.

### 6.4 Result

The experiment demonstrated that a single click can trigger multiple operations within an application.

However, the simulation did not demonstrate malware installation or vulnerability exploitation. It demonstrated the normal event-processing mechanism that applications use to respond to user interactions.

## 7. Practical Experiment Two: Cross-Site Scripting (XSS) Simulation

### 7.1 Objective

To investigate how an application may improperly handle user-provided input and how this can result in browser-side code execution.

### 7.2 Description

A local comment-section interface was created using HTML, CSS and JavaScript.

The interface allowed a user to enter a comment and display it using two different methods:

- An intentionally unsafe method using the JavaScript innerHTML property.
- A secure method using the JavaScript textContent property.

The purpose was to compare how the browser handles user input when it is interpreted as HTML versus when it is treated as ordinary text.

### 7.3 Procedure

1. A local web page was created with a comment input area.
2. Two buttons were added to the interface.
3. The first button displayed the entered comment using innerHTML.
4. The second button displayed the entered comment using textContent.
5. Ordinary text and HTML-formatted input were tested.
6. A harmless JavaScript execution demonstration was performed.
7. The results of both methods were compared.

### 7.4 Test One: Ordinary Text

Ordinary text was entered into the comment section and displayed using both methods.

The results were similar because ordinary text did not contain HTML elements or executable content.

### 7.5 Test Two: HTML Formatting

HTML formatting input was entered into the comment section.

When the input was displayed using innerHTML, the browser interpreted the HTML markup.

When the input was displayed using textContent, the browser displayed the markup as literal text instead of interpreting it.

This demonstrated that the two JavaScript properties handle input differently.

### 7.6 Test Three: Harmless JavaScript Execution

A harmless test input containing an HTML image element and an event handler was used in the local environment.

When processed by the intentionally unsafe display method, the browser could interpret the input as HTML and execute the harmless demonstration script when the event was triggered.

When the same input was processed using textContent, the browser displayed it as literal text and did not interpret the markup or execute the script.

The demonstration was performed locally and did not involve malware, data theft or unauthorized access.

## 8. Technical Explanation of the XSS Demonstration

### 8.1 The Vulnerable Method: innerHTML

The innerHTML property allows JavaScript to insert content into an element while the browser interprets that content as HTML.

If untrusted input is inserted using innerHTML, the browser may interpret injected markup and event handlers. This can create an XSS vulnerability.

The problem is not simply that a user entered text. The problem is that the application processed untrusted input in a way that allowed the browser to interpret it as markup or executable content.

### 8.2 The Secure Method: textContent

The textContent property inserts content as text rather than interpreting it as HTML.

When an application only intends to display a user's comment, textContent is generally a safer choice because the browser treats the input as text instead of parsing it as HTML markup.

### 8.3 Why the Difference Matters

The difference between innerHTML and textContent demonstrates how the way an application handles input can affect its security.

An application that improperly handles untrusted input may allow an attacker to inject content that the browser interprets in an unintended way.

This can potentially lead to XSS, depending on the context and the protections in place.

## 9. Real-World Case Study: Microsoft Discovers a TikTok Android Vulnerability

### 9.1 Background

On August 31, 2022, Microsoft published research describing a high-severity vulnerability in TikTok for Android that could potentially allow attackers to hijack a victim's account with a single click.

The vulnerability was identified as CVE-2022-28799.

Microsoft reported that the vulnerability involved multiple issues that could be combined into an exploit chain. A targeted user who clicked a specially crafted link could potentially have their TikTok account compromised.

### 9.2 How the Vulnerability Worked at a High Level

According to Microsoft's research, the vulnerability involved weaknesses in TikTok's handling and verification of deep links and its use of Android WebView and JavaScript interfaces.

A deep link is a link that can direct a user into a particular part or functionality of an application rather than simply opening a conventional webpage.

Microsoft found that TikTok's deep-link verification could be bypassed, potentially allowing an attacker to cause the application to load an unintended URL inside its WebView.

The WebView was connected to JavaScript interfaces that exposed certain application functionality. Under the vulnerable conditions described by Microsoft, this combination of weaknesses could allow an attacker to invoke functionality in the application without the user's intended authorization.

This could potentially allow an attacker to access or modify the victim's TikTok account.

### 9.3 Potential Impact

Microsoft reported that a successful attacker could potentially have gained access to a victim's TikTok account and performed actions such as:

- Accessing or modifying the victim's profile.
- Making private videos public.
- Sending messages on behalf of the victim.
- Uploading videos on behalf of the victim.
- Accessing certain sensitive account information and functionality.

The vulnerability was therefore a serious application-security issue because a seemingly simple interaction with a specially crafted link could potentially result in account compromise.

### 9.4 Was Malware Installed?

The Microsoft investigation did not establish that the vulnerability installed malware on the victim's device.

The documented vulnerability primarily concerned the possibility of TikTok account takeover through the abuse of application functionality exposed through a vulnerable link-handling and WebView mechanism.

This distinction is important because account compromise, browser-side code execution and operating-system-level malware installation are different security outcomes.

A vulnerability may allow an attacker to compromise an account without necessarily allowing the attacker to install malware on the device.

### 9.5 How the Vulnerability Was Resolved

Microsoft reported the vulnerability to TikTok through its responsible disclosure process.

TikTok subsequently released a fix addressing the vulnerability, which was identified as CVE-2022-28799.

Microsoft also reported that it found no evidence of exploitation of the vulnerability in the wild during its investigation.

Users were encouraged to ensure they were running the latest version of the application.

### 9.6 What This Case Study Demonstrates

This case study demonstrates that seemingly simple user interactions, such as clicking a link, may have serious security implications when an application contains vulnerabilities.

It also demonstrates how several security weaknesses may be combined to form an exploit chain.

The vulnerability was not caused simply by clicking a Like button. Instead, it involved the abuse of application functionality and security weaknesses associated with link handling and JavaScript interfaces.

This case study supports the theoretical concept investigated in this project: an interaction may act as a trigger for a security vulnerability, although the specific outcome depends on the vulnerability and the affected software.

## 10. Comparison Between the Simulations and a Real Malware Attack

The Like button simulation demonstrated a normal click event triggering programmed actions.

The XSS simulation demonstrated how unsafe handling of user input could allow a harmless script to execute within a local web page.

The TikTok case study demonstrated a documented real-world vulnerability in which a specially crafted link could potentially trigger a chain of application-security weaknesses and result in account takeover.

A real malware-installation scenario would be significantly more complex.

A real attack might involve a vulnerability in an application, browser, WebView component or operating system. Depending on the vulnerability, the attacker may need additional exploit techniques to bypass security restrictions, gain access to protected resources or deliver malicious software.

The experiments performed in this investigation did not reproduce such an attack.

They demonstrated two foundational concepts:

- User interactions can trigger application behavior.
- Improper handling of untrusted input can lead to browser-side security vulnerabilities.

The real-world case study further demonstrated how an application vulnerability may be abused through a seemingly simple interaction.

## 11. Security Measures and Mitigation

Developers and users can reduce the risks associated with software vulnerabilities and unsafe content processing through the following measures:

- Keep operating systems, applications and browsers updated.
- Use browser and application sandboxing.
- Avoid inserting untrusted input into HTML using unsafe methods.
- Use textContent when displaying content that should be treated as plain text.
- Apply context-appropriate output encoding.
- Use Content Security Policy (CSP) as an additional defensive measure.
- Restrict application permissions.
- Apply secure coding practices.
- Validate and properly handle application deep links.
- Avoid exposing unnecessary functionality through JavaScript bridges.
- Restrict WebView access to trusted content.
- Use security monitoring and endpoint protection.
- Avoid downloading files from untrusted sources.
- Conduct regular security testing and vulnerability assessments.

## 12. Limitations of the Investigation

The experiments were performed in a controlled local environment.

The Like button simulation demonstrated event handling but did not exploit a vulnerability.

The XSS experiment demonstrated unsafe HTML interpretation and harmless script execution, but it did not attempt to access private data, compromise accounts, bypass browser security or install malware.

The TikTok case study was based on Microsoft's published security research. The vulnerability was studied conceptually rather than reproduced.

The investigation did not test real social-media platforms or attempt to exploit real devices.

Therefore, the practical experiments demonstrate foundational web security concepts rather than a complete real-world malware attack.

## 13. Conclusion

This investigation explored the theoretical possibility of a seemingly harmless interaction triggering malicious activity when a software vulnerability exists.

The Like button simulation demonstrated how a click event can trigger multiple operations within a JavaScript application.

The XSS experiment demonstrated how unsafe handling of user input can allow a browser to interpret injected HTML and potentially execute scripts.

The Microsoft TikTok Android vulnerability case study further demonstrated that a specially crafted link could potentially exploit a chain of application-security weaknesses and allow account takeover. It highlighted the importance of secure link handling, proper WebView configuration and limiting the functionality exposed through JavaScript interfaces.

The investigation established that clicking a button does not inherently install malware. A successful malware-related attack would generally require a vulnerability or another mechanism that allows the attacker to bypass normal security protections.

The experiments also demonstrated the importance of secure input handling, browser sandboxing, software updates, secure coding practices and security testing.

Understanding how normal application behavior can be abused is an important foundation for cybersecurity research, vulnerability assessment, penetration testing and defensive security.

## 14. References

1. Microsoft Security Blog – Vulnerability in TikTok Android App Could Lead to One-Click Account Hijacking (August 31, 2022): https://www.microsoft.com/en-us/security/blog/2022/08/31/vulnerability-in-tiktok-android-app-could-lead-to-one-click-account-hijacking/

2. OWASP Cross-Site Scripting (XSS) Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

3. WHATWG HTML Standard: https://html.spec.whatwg.org/

4. OWASP Web Security guidance: https://owasp.org/
