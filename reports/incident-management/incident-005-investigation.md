# Incident 005 – Suspicious Remote Login (RDP)

## 1. Incident Identification
- Incident ID: 005
- Detection Platform: Wazuh SIEM
- Detection Rule ID: 100500
- Alert Level: 8
- Detection Date: 06 December 2026 (verify against original evidence)
- Affected Host: DESKTOP-STAU3TC
- Agent ID: 002
- Windows Event ID: 4624
- Logon Type: 10 (Remote Interactive)

## 2. Alert Description
Wazuh detected a successful Remote Desktop Protocol (RDP) login on the monitored Windows endpoint.

## 3. Investigation Findings
- User Account: SOC_RDP_Test
- Authentication Event: Successful login
- Logon Type: 10
- Detection Status: Successfully detected by Wazuh.
- Login source and authorization: To be verified from original event evidence.
- Test Context: Controlled SOC detection practical.

## 4. MITRE ATT&CK Mapping
- Tactic: Initial Access
- Technique: T1021.001
- Technique Name: Remote Desktop Protocol

## 5. Analyst Assessment
A successful RDP login was detected on the Windows endpoint. Remote access can be legitimate or suspicious depending on the account, source address, authorization and surrounding activity.

The event was generated during a controlled SOC detection practical. No unauthorized access or compromise is established by this test.

## 6. Response and Escalation
- Alert reviewed and validated.
- User account and login type identified.
- Existing Wazuh screenshot evidence preserved.
- Severity: Medium (provisional).
- Priority: Medium (provisional).
- Escalation: Recommend L2 SOC Analyst review if the login is unexpected or unauthorized.
- Recommended actions: Verify the user, source IP, login time, authorization and related activity.

## 7. Evidence
- File: Wazuh_RDP_Successful_Logon.png
- Additional evidence: Wazuh_RDP_Successful_Logon1.png
- Source: Wazuh Dashboard
- Detection Rule: 100500

## 8. Final Status
Controlled RDP detection test completed successfully.
Incident investigation documented.
No unauthorized access established by the controlled test.
