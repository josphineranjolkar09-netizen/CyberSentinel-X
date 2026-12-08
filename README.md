# Security Operations Center (SOC) Monitoring Project

## 1. Project Overview

This project demonstrates the implementation of a basic Security Operations Center (SOC) monitoring environment using Wazuh, Suricata, and Snort.

The objective is to monitor endpoint activities, detect suspicious login attempts, generate security alerts, and configure automated email notifications.

## 2. Project Objectives

- Configure centralized security monitoring.
- Monitor Ubuntu endpoint activity.
- Detect SSH brute-force and failed login attempts.
- Configure automated email alert notifications.
- Explore log retention and tamper resistance.
- Integrate Suricata and Snort alerts with Wazuh.
- Create custom detection rules for network traffic.

## 3. Tools and Technologies

- Wazuh 4.13.1
- Ubuntu Linux
- Kali Linux
- Suricata IDS
- Snort IDS (2.9.15.1)
- Postfix
- Gmail SMTP
- VMware Workstation

## 4. Project Implementation Stages

1. Endpoint Monitoring
2. SSH Attack Detection
3. Automated Email Alert Notifications
4. Centralized Monitoring
5. Log Retention and Tamper Resistance
6. Suricata Integration
7. Snort Integration

## 5. Project Directory Structure

- `docs/` – Stage-wise documentation
- `evidence/` – Practical evidence and screenshots
- `architecture/` – Project architecture diagrams


## 6. Project Status

Implementation Stages 1–7 have been completed and verified, including Suricata and Snort integration with Wazuh.

## 7. Security Note

Sensitive credentials, Gmail App Passwords, and authentication secrets must never be included in project documentation or uploaded to GitHub.


## 8. Stage 6 - Suricata Integration with Wazuh

Architecture

Suricata runs on the Ubuntu Agent VM and monitors network traffic through the `ens33` interface.

Suricata generates JSON events in `/var/log/suricata/eve.json`.

The Wazuh Agent collects these events using JSON log collection and forwards them to the Wazuh Manager.

The Manager processes matching events and generates centralized security alerts.

### Environment

- Wazuh Manager: jazz-virtual-machine
- Wazuh Agent: josphine-ubuntu
- Agent IP: 192.168.180.128
- Manager IP: 192.168.180.130
- Wazuh version: 4.13.1
- Suricata version: 8.0.7

### Suricata Detection Test

- Custom Suricata SID: 1000001
- Alert message: LOCAL TEST - ICMP Ping Detected
- Priority: 3
- Wazuh alert rule: 86601

ICMP traffic triggered the custom Suricata rule. The resulting events were collected by the Wazuh Agent and successfully processed by the Wazuh Manager.

### Wazuh Agent Configuration

The following configuration was added to `/var/ossec/etc/ossec.conf`:

    <localfile>
      <log_format>json</log_format>
      <location>/var/log/suricata/eve.json</location>
      <only-future-events>yes</only-future-events>
    </localfile>

### Verification

Agent VM:

    sudo tail -n 5 /var/log/suricata/eve.json

Manager VM:

    sudo /var/ossec/bin/agent_control -lc
    sudo grep -i 'suricata' /var/ossec/logs/alerts/alerts.json | tail -n 10

### Evidence

- `evidence/screenshots/stage-04-suricata-wazuh-alert.png`

**Status:** Completed and verified.



## 9. Stage 5 - Log Retention and Tamper Detection

### Log Retention Configuration

Wazuh built-in log rotation was verified on the Manager.

- Log rotation enabled: `monitord.rotate_log=1`
- Rotation size: 512 MB
- Daily rotations retained: 12
- Compressed historical alert logs were verified under `/var/ossec/logs/alerts/`.

### Alert Index Retention Policy

An Index State Management (ISM) policy was configured in the Wazuh Dashboard.

- Policy ID: `wazuh-alert-retention-policy`
- Index pattern: `wazuh-alerts-*`
- Retention period: 90 days
- Action: Delete matching alert indices after they reach 90 days.

**Note:** This policy deletes entire matching indices, not individual alerts. It is configured as a lab retention policy.

### File Integrity Monitoring (FIM)

Real-time file integrity monitoring was configured on the Ubuntu Agent.

Monitored test directory:

`/var/log/soc-tamper-test`

Configuration:

    <directories check_all="yes" realtime="yes">/var/log/soc-tamper-test</directories>

A test file was created and then modified to simulate an unauthorized file change.

### Detection Results

Wazuh successfully generated the following alerts:

| Rule ID | Alert Description | Level |
|---|---|---|
| 554 | File added to the system | 5 |
| 550 | Integrity checksum changed | 7 |

The modification alert identified changes to file size, modification time, and file hashes, including SHA-256.

This confirms that Wazuh detected the file modification in real time. FIM provides detection and monitoring; it does not prevent the modification.

### Evidence

- `evidence/screenshots/stage-05-fim-tamper-detection.png`
**Status:** Completed and verified.




## 10. Stage 7 - Snort Integration with Wazuh

### Architecture

Snort IDS runs on the Ubuntu Agent VM and monitors network traffic through the `ens33` interface.

Custom Snort detection rules are configured in:

`/etc/snort/rules/local.rules`

Snort generates fast-format alerts in:

`/var/log/snort/snort.alert.fast`

The Wazuh Agent collects this file using the `snort-fast` log format and forwards the events to the Wazuh Manager. Custom Wazuh rules classify FTP, ICMP, and HTTP connection attempts.

### Custom Snort Detection Rules

| Traffic Type | Snort SID | Detection Message |
|---|---:|---|
| FTP | 1000001 | FTP Connection attempt |
| ICMP | 1000002 | ICMP Connection attempt |
| HTTP | 1000003 | HTTP Connection attempt |

### Custom Wazuh Detection Rules

| Traffic Type | Wazuh Rule ID | Level |
|---|---:|---:|
| FTP | 100101 | 8 |
| ICMP | 100102 | 8 |
| HTTP | 100103 | 8 |

The custom rules are configured in:

`/var/ossec/etc/rules/local_rules.xml`

### Verification

The detection tests were initiated from the Kali Linux VM (`192.168.180.132`) against the Ubuntu Agent (`192.168.180.128`).

- ICMP traffic was generated using `ping`.
- FTP connection attempts were tested against TCP port 21.
- HTTP connection attempts were tested against TCP port 80.

All three traffic types generated Snort alerts, which were successfully collected and matched by the custom Wazuh rules.

### Important Test Limitations

These tests demonstrate detection of network connection attempts. They do not demonstrate a successful FTP login, FTP file transfer, or exploitation.

Snort was configured and tested in IDS mode. It detects and reports matching traffic; it was not configured to block traffic.

### Evidence

- `evidence/screenshots/stage-05-snort-wazuh-integration.png`
- `evidence/screenshots/stage-05-suricata-wazuh-integration.png`


## 11. End-to-End Attack and Detection Validation

This stage demonstrates controlled security testing against the lab environment and centralized detection using Wazuh.

### Environment

- Attacker VM: Kali Linux (`192.168.180.132`)
- Ubuntu Agent: `josphine-ubuntu` (`192.168.180.128`)
- Wazuh Manager: `jazz-virtual-machine` (`192.168.180.130`)
- SIEM: Wazuh 4.13.1

### Scenario 1: SSH Failed Login Detection

**Test:** Controlled SSH authentication failures were generated from Kali Linux using a non-existent username.

**Target:** Ubuntu Agent SSH service.

**Detection results:**

| Wazuh Rule ID | Description | Level |
|---|---|---:|
| 5710 | Attempt to login using a non-existent user | 5 |
| 5503 | PAM: User login failed | 5 |
| 2502 | User missed the password more than one time | 10 |

Wazuh successfully detected the failed authentication activity and associated events with the source IP address.

**Evidence:** `evidence/screenshots/attack-01-ssh-wazuh-alert.png`

### Scenario 2: SQL Injection-Style Login Attempt

**Test:** A controlled SQL injection-style input was submitted to the VAPT application's login endpoint.

**Target:** Fixed PHP login application.

**Application response:** `Invalid username or password.`

The application rejected the login attempt. No authentication bypass occurred.

**Wazuh detection:**

| Field | Result |
|---|---|
| Rule ID | 2501 |
| Description | User authentication failure |
| Level | 5 |
| Log source | `php-server.log` |

Wazuh detected the application's failed-authentication audit event. The current application logging does not classify the payload specifically as SQL injection.

**Evidence:** `evidence/screenshots/attack-02-sqli-wazuh-alert.png`

### Scenario 3: File Upload Rejection Detection

**Test:** A harmless text file with a `.php` filename was submitted to the fixed upload endpoint. No executable code was used or executed.

**Target:** `upload_fixed.php`

**Application response:** `File type not allowed.`

The application rejected the file because its extension was not included in the allowed-extension list.

A custom application audit message was generated and collected by Wazuh.

**Custom Wazuh detection:**

| Field | Result |
|---|---|
| Decoder | `soc-upload-rejected` |
| Rule ID | 100105 |
| Level | 8 |
| Description | Rejected file upload - disallowed extension |
| Log source | `php-server.log` |
| Groups | `web`, `application_security`, `file_upload` |

A custom Wazuh decoder and rule were configured to identify rejected file-upload events.

**Evidence:** `evidence/screenshots/attack-03-upload-wazuh-alert.png`

### Overall Results

All three controlled scenarios produced the expected application or endpoint responses, and their corresponding Wazuh detection results were verified.

The exercises demonstrate endpoint monitoring, application audit logging, custom Wazuh decoder development, custom detection rules, and centralized security alerting.

**Important limitation:** These tests demonstrate detection of controlled security events. They do not demonstrate successful system compromise or exploitation.


## 12. Supporting Documentation

- [Stage 3 - Email Alert Notifications](docs/stage-03-email-alert-notifications.md)
- [Wazuh Archives Integration with Elasticsearch](docs/wazuh-archives-integration.md)
- [End-to-End Attack Detection and Validation](docs/end-to-end-attack-detection.md)


### Windows Security Audit Log Clearing Detection – Event ID 1102

**Objective:** Validate detection of Windows Security audit log clearing through Windows Security Event ID 1102 and centralized Wazuh monitoring.

**Test activity:** Cleared the Windows Security event log using an elevated PowerShell session with `wevtutil cl Security`.

**Windows verification:** Confirmed Event ID `1102` in Windows Event Viewer using PowerShell. The event message was `The audit log was cleared.`

**Wazuh detection:**
- Agent: `DESKTOP-STAU3TC` (ID `002`)
- Event ID: `1102`
- Wazuh Rule ID: `63103`
- Alert Level: `5`
- Description: `The audit log was cleared`
- MITRE ATT&CK: `T1070` – Indicator Removal
- Tactic: Defense Evasion
- Decoder: `windows_eventchannel`

**Result:** Successfully verified Windows event generation, Wazuh archive collection, and rule-based alert detection.

**Evidence:** `evidence/screenshots/Windows Logs/Wazuh_Windows_Security_Log_Cleared_Event1102.png`

**Conclusion:** Windows Security Event ID 1102 provides valuable telemetry for detecting audit log clearing, an activity that may indicate an attempt to remove evidence and evade detection.


### Linux Security Monitoring and Privilege Escalation Detection

**Objective:** Validate Linux authentication monitoring, user account management monitoring, and privilege escalation detection using Wazuh.

**1. SSH Authentication Monitoring**
- Monitored SSH authentication activity on the Ubuntu endpoint.
- Verified SSH authentication events in Wazuh archives.
- Evidence: `evidence/screenshots/Wazuh_Ubuntu_SSH_Authentication_Monitoring.png`

**2. Sudo Authentication Monitoring**
- Monitored sudo authentication and privileged command execution.
- Verified sudo-related events through centralized Wazuh logging.
- Evidence: `evidence/screenshots/Wazuh_Ubuntu_Sudo_Authentication_Monitoring.png`

**3. Linux User Account Monitoring**
- Monitored Linux user account creation and deletion.
- Verified account management events through Wazuh.
- Evidence: `evidence/screenshots/Wazuh_Ubuntu_User_Account_Created_Deleted.png`

**4. Linux Privilege Escalation Detection – pkexec**
- Executed a controlled `pkexec id` test on the Ubuntu endpoint.
- Confirmed execution with root privileges.
- Agent: `josphine-ubuntu` (ID `001`)
- Custom Wazuh Rule ID: `100600`
- Alert Level: `10`
- Detection: `CyberSentinel X: Linux pkexec privilege escalation activity detected`
- MITRE ATT&CK: `T1548.001` – Setuid and Setgid
- Log source: `/var/log/auth.log` and journald
- Evidence: `evidence/screenshots/Wazuh_Linux_Privilege_Escalation_Pkexec.png`

**Result:** Successfully verified Linux event collection and custom Wazuh detection of pkexec privilege escalation activity.

**Conclusion:** Linux authentication, account management, and privileged execution monitoring provide useful visibility into suspicious administrative activity and potential privilege escalation attempts.

---

### Windows Sysmon Process Monitoring

**Objective:** Validate process creation monitoring on the Windows endpoint through Sysmon and centralized collection using Wazuh.

**Test activity:** Launched Notepad as a controlled process creation test.

**Result:** Successfully captured Sysmon Event ID 1 and verified centralized event collection through the Wazuh Manager.

**Evidence:**

![Sysmon Event ID 1 - Process Creation](evidence/screenshots/Sysmon_EventID_1_Process_Creation.png)


### Windows Sysmon File Creation Time Monitoring – Event ID 2

**Objective:** Validate monitoring of file creation timestamp modifications through Sysmon.

**Result:** Event ID 2 was generated on the Windows endpoint. The captured evidence records Event ID 2, Event Record ID 63780, and the endpoint DESKTOP-STAU3TC.

**Evidence:**

![Sysmon Event ID 2 - File Creation Time Changed](evidence/screenshots/Sysmon_EventID_2_File_Creation_Time_Changed.png)

Supporting event metadata: `evidence/sysmon/event-id-2-evidence.json`

### Windows File Creation Monitoring – Sysmon Event ID 11

**Objective:** Validate Windows file creation monitoring through Sysmon and centralized event collection using Wazuh.

**Test activity:** Created `SOC_Event11_Test.txt` in the Windows Downloads directory using PowerShell.

**Observed evidence:**
- Event ID: 11 (FileCreate)
- Process: `powershell.exe`
- User: `DESKTOP-STAU3TC\HITEC`
- Target: `C:\Users\HITEC\Downloads\SOC_Event11_Test.txt`
- Timestamp: 20 November 2026, 1:46:42 PM IST

**Additional observations:** Chrome-generated file creation events were also identified, including temporary download files and NTFS Zone.Identifier alternate data streams.

**Result:** Successfully verified local Sysmon event generation and corresponding event visibility in Wazuh Discover. Process attribution, target filename and user information were available for investigation.

**Conclusion:** Sysmon Event ID 11 provides useful endpoint telemetry for monitoring file creation and supporting SOC investigations. File creation events require contextual analysis before being classified as suspicious.

**Evidence:**

![PowerShell Verification](evidence/Sysmon_Event11_PowerShell_Verification.png)

![Wazuh Discover](evidence/Sysmon_Event11_Wazuh_Discover.png)


### Windows Registry Monitoring – Sysmon Event IDs 12, 13 and 14

Sysmon registry monitoring was tested to verify the detection of registry object creation, deletion, value modification, and key renaming.

#### Event ID 12 – Registry Object Create and Delete

- Monitored registry object creation and deletion.
- Verified registry deletion activity in Windows Event Viewer.
- Evidence:
  - `evidence/screenshots/Sysmon_Event12_Registry_Create_Delete_Verification.png`
  - `evidence/screenshots/Sysmon_EventID12_Registry_Delete.png`

#### Event ID 13 – Registry Value Set

- Tested registry value modification.
- Verified that Sysmon recorded the registry value set operation.
- Evidence:
  - `evidence/screenshots/Sysmon_EventID13_SetValue.png`

#### Event ID 14 – Registry Key Rename

- Generated a registry key rename operation using PowerShell.
- Verified the Sysmon event with `EventType: RenameKey`.
- Confirmed that the corresponding Event ID 14 record was received in Wazuh.
- Evidence:
  - `evidence/screenshots/Sysmon_EventID_14_Registry_RenameKey_Wazuh_Confirmation.png`

**Status:** Event IDs 12, 13 and 14 testing completed. Screenshots captured for documentation.

### Windows Sysmon - Account Discovery Detection

Wazuh successfully detected Windows account discovery activity
captured through Sysmon Event ID 1 (Process Create).

The observed command was:

`net user guest`

Detection details:

- Wazuh Rule ID: 92039
- Rule Level: 3
- Description: A net.exe account discovery command was initiated
- MITRE ATT&CK Technique: T1087 - Account Discovery
- Tactic: Discovery

An additional Sysmon detection identified the launch of
`sdbinst.exe`, mapped to MITRE ATT&CK T1546.011 (Application Shimming).

These detections demonstrate Windows process monitoring,
centralized event collection, and MITRE ATT&CK mapping through Wazuh.
The alerts require contextual investigation and do not independently
confirm malicious activity.

Evidence: `evidence/screenshots/stage-windows-sysmon-account-discovery.png`


**Status:** Completed and verified.


### Windows Sysmon Network Connection Monitoring – Event ID 3

**Objective:** Validate Sysmon network connection monitoring on the Windows endpoint.

**Test activity:** Captured a Windows network connection event through Sysmon.

**Result:** Sysmon Event ID 3 evidence was captured for network connection monitoring.

**Evidence:**

![Sysmon Event ID 3 - Network Connection](evidence/Sysmon_EventID_3_Network_Connection.png)


### Windows Sysmon Process Termination Monitoring – Event ID 5

**Objective:** Validate process termination monitoring through Sysmon.

**Test activity:** Captured a process termination event on the Windows endpoint.

**Result:** Sysmon Event ID 5 evidence was captured for process termination monitoring.

**Evidence:**

![Sysmon Event ID 5 - Process Termination](evidence/Sysmon_EventID_5_Process_Termination.png)


### TCP Three-Way Handshake Analysis Using Wireshark

**Objective:** To capture and analyze the TCP connection establishment process using Wireshark.

**Methodology:** Generated HTTPS traffic from the Ubuntu VM using `curl -I https://example.com` and analyzed the TCP packets using the Wireshark display filter `tcp.port == 443`.

**Observations:**
1. SYN: Client initiated a TCP connection.
2. SYN-ACK: Server acknowledged the connection request.
3. ACK: Client acknowledged the server response.

**Result:** Successfully captured and verified all three stages of the TCP Three-Way Handshake.

**Security Relevance:** Understanding TCP handshake traffic helps SOC analysts investigate network connections, recognize SYN scanning activity, and identify potential SYN flood attacks.

**Evidence:**

![TCP Three-Way Handshake](evidence/screenshots/wireshark/Wireshark_TCP_Three_Way_Handshake.png)


### TCP SYN Port Scan Analysis Using Wireshark

**Objective:** To analyze TCP SYN scan traffic and identify open and closed ports on the target system.

**Source:** Kali Linux (`192.168.180.132`)

**Target:** Ubuntu Linux (`192.168.180.128`)

**Methodology:** Performed TCP port scanning in the lab and captured the network traffic using Wireshark. Analyzed TCP flags and responses to determine port states.

**Analysis:**
- **SYN:** Connection request initiated by the scanner.
- **SYN, ACK:** Target indicates that the TCP port is open and accepting connections.
- **RST, ACK:** Target indicates that the TCP port is closed.
- Observed TCP connection requests and responses to understand port scanning behavior.

**Tools:** Nmap, Wireshark

**Evidence screenshots:**
- `Wireshark_TCP_SYN_Scan_Requests.png`
- `Wireshark_TCP_SYN_Scan_Detection.png`
- `Wireshark_TCP_SYN_Scan_Open_Ports.png`
- `Wireshark_TCP_SYN_Scan_Closed_Ports.png`

![TCP SYN Scan Requests](evidence/screenshots/wireshark/Wireshark_TCP_SYN_Scan_Requests.png)

![TCP SYN Scan Detection](evidence/screenshots/wireshark/Wireshark_TCP_SYN_Scan_Detection.png)

![TCP Open Ports](evidence/screenshots/wireshark/Wireshark_TCP_SYN_Scan_Open_Ports.png)

![TCP Closed Ports](evidence/screenshots/wireshark/Wireshark_TCP_SYN_Scan_Closed_Ports.png)

**Learning Outcome:** Learned to distinguish open and closed TCP ports by analyzing TCP flags, understand SYN scan behavior, and identify network reconnaissance activity through packet capture analysis.

### ICMP Ping Traffic Analysis Using Wireshark

**Objective:** To capture and analyze ICMP Echo Request and Echo Reply packets.

**Source:** Kali Linux (`192.168.180.132`)

**Destination:** Ubuntu Linux (`192.168.180.128`)

**Methodology:** Generated ICMP traffic using `ping -c 4 192.168.180.128` and analyzed the packets using Wireshark with the display filter `icmp`.

**Analysis:**
- ICMP Echo Request (Type 8): Request sent from Kali to Ubuntu.
- ICMP Echo Reply (Type 0): Response sent from Ubuntu to Kali.
- Verified source and destination IP addresses and ICMP packet sequence numbers.
- Observed successful request-response communication.

**Tool:** Wireshark

**Evidence:**

![Wireshark ICMP Ping Analysis](evidence/screenshots/wireshark/Wireshark_ICMP_Ping_Analysis.png)

**Learning Outcome:** Understood ICMP communication, Echo Request and Echo Reply packets, and network connectivity verification.

### DNS Query and Response Analysis Using Wireshark

**Objective:** Capture and analyze DNS queries and responses using Wireshark.

**Methodology:** Generated DNS traffic and analyzed query and response packets using Wireshark.

**Observations:**
1. Identified DNS query packets.
2. Identified DNS response packets.
3. Verified domain name resolution and returned IP addresses.

**Result:** Successfully captured and analyzed DNS query and response traffic.

**Security Relevance:** DNS traffic analysis helps SOC analysts investigate suspicious domain lookups, potential DNS tunneling, and malicious domain communication.

**Evidence:**

![Wireshark DNS Query and Response](evidence/screenshots/wireshark/Wireshark_DNS_Query_Response.png)

---

## Threat Intelligence Using VirusTotal

**Objective:** Investigate a file using VirusTotal and understand how threat intelligence supports SOC operations.

**Tool:** VirusTotal

**Sample:** EICAR Antivirus Test File

**Investigation Activities:**
- Searched the SHA-256 hash of the EICAR test file.
- Analyzed antivirus vendor detection results.
- Examined file hashes, type and size.
- Reviewed file submission and analysis history.
- Investigated associated filenames.
- Examined related domains, IP addresses, execution parents and dropped files.

**Key Learning Outcomes:**
- Understood hash-based threat intelligence.
- Learned to interpret antivirus detection results.
- Investigated file metadata and historical information.
- Understood relationships between files and network indicators.
- Learned how VirusTotal supports SOC threat investigations.

**Evidence Screenshots:**

![VirusTotal Detection](evidence/virustotal/VirusTotal_EICAR_File_Detection.png)

![VirusTotal Basic Properties](evidence/virustotal/VirusTotal_EICAR_File_Basic_Properties.png)

![VirusTotal History](evidence/virustotal/VirusTotal_EICAR_File_History.png)

![VirusTotal Names](evidence/virustotal/VirusTotal_EICAR_File_Names.png)

![VirusTotal Relations](evidence/virustotal/VirusTotal_EICAR_File_Relations.png)

**Detailed Documentation:** [VirusTotal Threat Intelligence](docs/virustotal-threat-intelligence.md)

**Result:** Successfully completed a VirusTotal threat intelligence investigation using the EICAR antivirus test file.

---

## Threat Detection Using Sigma Rules

**Objective:** Develop and test a Sigma detection rule to identify suspicious PowerShell execution using encoded commands.

**Tool:** Sigma CLI 3.1.0

**Detection Rule:** `sigma-rules/suspicious_powershell_execution.yml`

**Detection Details:**
- Detects PowerShell execution using `powershell.exe` or `pwsh.exe`.
- Identifies encoded command arguments such as `-enc` and `-encodedcommand`.
- Uses Windows process creation as its log source.
- Maps the detection to MITRE ATT&CK T1059.001 (PowerShell).

**Implementation Activities:**
- Created and validated a custom Sigma YAML rule with zero errors.
- Installed the Elasticsearch conversion backend.
- Converted the Sigma rule into an Elasticsearch Lucene query.
- Saved the converted query in `sigma-rules/suspicious_powershell_execution_lucene.txt`.
- Generated and executed a Base64-encoded PowerShell test command.
- Verified Sysmon Event ID 1 in Wazuh archives.
- Tested the equivalent Lucene detection conditions against the archived event using Wazuh field mappings.
- Verified the corresponding Wazuh alert.

**Detection Evidence:**
- Endpoint: `DESKTOP-STAU3TC`
- Sysmon Event ID: `1`
- Event Record ID: `81027`
- Wazuh Rule ID: `92057`
- Wazuh Alert Level: `12`
- Alert Description: PowerShell.exe spawned a PowerShell process which executed a Base64 encoded command.

**Supporting Files:**
- `sigma-rules/powershell_encoded_command_test.md`
- `sigma-rules/suspicious_powershell_execution_lucene.txt`

**Key Learning Outcomes:**
- Understood Sigma-based threat detection.
- Learned Sigma YAML rule creation and validation.
- Practiced Sigma-to-Lucene conversion.
- Understood field mapping between ECS and Wazuh Sysmon events.
- Verified detection conditions against real collected endpoint telemetry.
- Understood the distinction between Sigma query testing and native Wazuh alert generation.

**Result:** Successfully created and validated a custom Sigma rule, converted it into a Lucene query, tested its equivalent detection conditions against Wazuh archives, and verified a corresponding Wazuh PowerShell alert.


### Multiple Failed Login Attempts Detection

**Objective:** Detect repeated failed Windows login attempts that may indicate a brute-force attack.

**Detection Details:**
- **Detection Name:** Multiple Failed Login Attempts Detection
- **Platform:** Windows
- **Log Source:** Windows Security Event Log
- **Event ID:** 4625 – Failed Logon
- **Detection Tool:** Wazuh
- **Rule Type:** Frequency-based correlation rule
- **Detection Threshold:** 5 failed login attempts within 5 minutes
- **MITRE ATT&CK:** T1110 – Brute Force

**Detection Logic:**
1. Monitor Windows Security Event ID 4625.
2. Identify repeated failed login attempts.
3. Correlate attempts using the target username.
4. Generate a Wazuh alert when the configured threshold is reached.

**Rule File:**
`wazuh-rules/multiple_failed_logins.xml`

**Evidence:**
- Wazuh alert screenshot: `evidence/screenshots/Windows Logs/Multiple_Failed_Login_Detection_Wazuh.png`

**Expected Outcome:**

Wazuh should generate an alert when multiple failed login attempts meet the configured correlation threshold.

**Status:**
Successfully tested and verified in Wazuh. Five failed Windows login attempts within five minutes triggered correlation rule 100200 (Level 10).



### Suspicious Scheduled Task Creation Detection

**Objective:** Detect suspicious Windows scheduled task creation that may indicate persistence or execution through scheduled tasks.

**Detection Details:**
- **Detection Name:** Suspicious Scheduled Task Creation
- **Platform:** Windows
- **Log Source:** Microsoft Sysmon Operational Log
- **Sysmon Event ID:** 1 – Process Creation
- **Process:** schtasks.exe
- **Detection Tool:** Sigma and Wazuh
- **Sigma Rule:** sigma-rules/suspicious_scheduled_task_creation.yml
- **Wazuh Rule ID:** 100106
- **Wazuh Alert Level:** 10
- **MITRE ATT&CK:** T1053.005 – Scheduled Task

**Detection Logic:**
1. Monitor Windows process creation events.
2. Identify execution of schtasks.exe.
3. Detect commands containing the /create argument.
4. Generate a Wazuh alert through the custom detection rule.

**Test Command:**

schtasks.exe /create /tn SOC_ScheduledTask_Test2 /tr notepad.exe /sc once /st 23:59 /f

**Verified Results:**
- Sysmon Event ID 1 successfully captured the process creation.
- Wazuh received the Windows event from DESKTOP-STAU3TC.
- Custom Wazuh rule 100106 triggered successfully.
- Alert level: 10.
- MITRE ATT&CK mapping: T1053.005.

**Evidence:**
- Wazuh dashboard detection verified.
- Screenshot: `evidence/screenshots/Windows Logs/Wazuh_ScheduledTask_Detection.png`

**Status:** Successfully tested and verified in Wazuh.
**Limitation:** The Sigma rule was validated and converted to Lucene. End-to-end Wazuh alert generation using the converted Sigma query has not yet been verified.


### Windows Security Log Cleared Detection

**Objective:** Detect attempts to clear the Windows Security event log, which may indicate efforts to remove evidence of suspicious activity.

**Detection Details:**
- Windows Security Event ID: `1102`
- Sigma rule: `sigma-rules/windows_security_log_cleared.yml`
- Lucene query: `sigma-rules/windows_security_log_cleared_lucene.txt`
- Detection condition: `winlog.channel:Security AND event.code:1102`
- MITRE ATT&CK: T1070.001 – Clear Windows Event Logs

**Validation:**
- Created a Sigma rule targeting Windows Security Event ID 1102.
- Prepared the equivalent Lucene query for Wazuh archive searches.
- Captured the Wazuh evidence for the Windows Security Log Cleared event.

**Detection Evidence:**

Screenshot: `evidence/screenshots/Windows Logs/Wazuh_Windows_Security_Log_Cleared_Event1102.png`

### Remote Desktop Protocol (RDP) Login Detection

**Objective:** Monitor successful Remote Desktop logins on the Windows endpoint using Wazuh and Windows Security audit events.

**Test Environment:**
- Attacker machine: Kali Linux (`192.168.180.132`)
- Target machine: Windows (`DESKTOP-STAU3TC`)
- Wazuh Agent ID: `002`
- Test account: `SOC_RDP_Test`

**Detection Details:**
- Windows Security Event ID: `4624` – Successful logon
- Logon Type: `10` – Remote Interactive (RDP)
- Wazuh Rule ID: `100500`
- Source IP: `192.168.180.132`
- Logoff Event ID: `4634`

**Validation:**
- Established an RDP session from Kali Linux to the Windows endpoint.
- Verified successful RDP authentication through Event ID 4624.
- Confirmed Logon Type 10 and the source IP address.
- Verified the corresponding session logoff through Event ID 4634.
- Confirmed Windows Security events in Wazuh archives and Discover.

**Evidence:**
- Screenshot: `evidence/screenshots/Windows Logs/Wazuh_RDP_Successful_Logon.png`

**Status:** Successfully tested and verified in Wazuh.


### Suspicious DNS Query Detection

**Objective:** Identify unusually long DNS query names that may indicate suspicious DNS-based communication.

**Technology:** Suricata, Wazuh, Sigma, Lucene

**MITRE ATT&CK:** T1071.004 – DNS

**Verification Results:**
- Suricata DNS events successfully reached Wazuh archives.
- Test DNS query `test123456789abcdef.example.com` was found in `archives.json`.
- Sigma rule syntax and condition validation completed.
- Sigma-to-Lucene conversion was performed.

**Current Status:**  verified.

**Evidence:**
- Screenshot: `evidence/screenshots/Suspicious_DNS_Query_Wazuh_Archive.png`

**Limitation:** End-to-end detection of unusually long DNS query names as a Wazuh alert has  been confirmed.


### Windows Logs Evidence Screenshots

Windows Security and Wazuh detection screenshots are organized in
`evidence/screenshots/Windows Logs/`.

Evidence includes:
- Windows failed login – Event ID 4625
- Special privileges assigned – Event ID 4672
- User account created – Event ID 4720
- User account deleted – Event ID 4726
- Windows Security log cleared – Event ID 1102
- Successful RDP login
- Multiple failed login detection
- Scheduled task creation detection


## Bash and Python Automation

Tested the following automation scripts successfully.

### Bash Scripts
- `scripts/bash/failed_login_monitor.sh`
  - Detects SSH failed login attempts.
  - Displays total attempts and detection threshold.
  - Runtime test completed successfully.

- `scripts/bash/wazuh_log_collector.sh`
  - Collects security events from Wazuh archives.
  - Generated JSON report containing 769 security events.
  - Runtime test completed successfully using sudo.

### Python Scripts
- `scripts/python/security_log_analyzer.py`
  - Analyzes Wazuh security logs.
  - Identified 6 PAM and 10 SSH authentication failures.
  - Runtime test completed successfully.

- `scripts/python/suspicious_ip_detector.py`
  - Detects suspicious IP addresses based on failed login thresholds.
  - Detected 192.168.180.132 with 8 failed attempts.
  - Runtime test completed successfully.

### Report Validation
- Generated report: `reports/wazuh_security_events_20261207_161234.json`
- Total records: 769
- JSON Lines validation: Passed
- Invalid records: 0


### 12. Incident Management: Alert Triage, Investigation, Escalation and Reporting

#### 12.1 Alert Triage
- Monitored Wazuh security alerts for suspicious account-discovery activity.
- Identified and confirmed the account-discovery detection.
- Reviewed the alert details and associated event information.
- Classified the activity as authorized lab testing.

#### 12.2 Incident Investigation
- Examined the generated security event and its detection details.
- Verified that the activity originated from an authorized lab exercise.
- Confirmed that the detection rule correctly identified the account-discovery behavior.
- No evidence of unauthorized account discovery was identified during the investigation.

#### 12.3 Escalation Decision
- Decision: No escalation required.
- Reason: The activity was intentionally generated as part of authorized security testing.
- Classification: Benign test activity.
- The alert was retained as evidence of successful detection and investigation.

#### 12.4 Incident Reporting
The investigation outcome was documented with the following details:

| Field | Result |
|---|---|
| Detection | Account-discovery activity |
| Detection status | Confirmed |
| Investigation | Completed |
| Classification | Benign test activity |
| Escalation | Not required |
| Final disposition | Closed – Authorized Lab Activity |

**Outcome:** Successfully demonstrated the SOC incident-management workflow, including alert triage, investigation, escalation decision-making and incident reporting.
