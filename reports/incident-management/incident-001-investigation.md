# Incident 001 – Windows Account Discovery

## 1. Alert Details
- Detection Source: Wazuh SIEM
- Rule ID: 92039
- Alert Description: A net.exe account discovery command was initiated
- Detection Level: 3
- MITRE ATT&CK: T1087 – Account Discovery
- Endpoint: DESKTOP-STAU3TC
- User: DESKTOP-STAU3TC\HITEC
- Test Account: SOC_Incident_Test

## 2. Alert Triage
The Wazuh alert was reviewed and confirmed as account-discovery activity.

## 3. Investigation
- Examined the Sysmon Process Creation event (Event ID 1).
- Identified net.exe and net1.exe execution.
- Reviewed the command line and parent process.
- Verified that the activity was generated during an authorized lab test.

## 4. Incident Classification
Benign authorized security testing.

## 5. Escalation Decision
Escalation was not required because the activity was authorized and no unauthorized behavior was identified.

## 6. Incident Reporting
The detection and investigation evidence were preserved in:

`incident-001-alert-evidence.json`

## 7. Closure
Final Status: Closed – Benign Lab Activity.

Outcome: Successfully demonstrated alert triage, investigation, classification, escalation decision-making and reporting using Wazuh.
