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
