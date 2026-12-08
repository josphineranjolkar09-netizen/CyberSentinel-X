CyberSentinel X – Incident Escalation Register

1. Purpose

This register documents incident severity assessment, prioritization, escalation decisions and recommended response actions for incidents identified during CyberSentinel X SOC monitoring exercises.


2. Incident Tracking Summary

| Incident ID | Incident | Severity | Priority | Escalation |
|---|---|---|---|---|
| 001 | SSH Brute Force Attempts | High | High | L1 to L2 |
| 002 | Windows Account Discovery | Medium (Provisional) | Medium (Provisional) | L1 to L2 |
| 003 | PowerShell Encoded Command Execution | High | High | L1 to L2 |
| 004 | Windows Security Log Cleared | High (Provisional) | High (Provisional) | L1 to L2 |
| 005 | Suspicious Remote Login (RDP) | Medium (Provisional) | Medium (Provisional) | L1 to L2 if unauthorized |

**Note:** Severity and priority assignments are provisional training assessments. Actual severity depends on asset criticality, authorization, business impact and investigation findings.

## Incident 001 – SSH Brute Force Attempts

- Detection: Multiple SSH authentication failures.
- Severity: High.
- Priority: High.
- Escalation: L1 SOC Analyst to L2 SOC Analyst.
- Justification: Repeated authentication failures may indicate an attempt to gain unauthorized access.
- Recommended Actions:
  - Review source IP address.
  - Examine authentication logs.
  - Check whether any successful login followed the failures.
  - Recommend blocking the source IP according to organizational policy.
- Status: Investigation documented.

## Incident 002 – Windows Account Discovery

- Detection: Windows account discovery activity.
- Severity: Medium (Provisional).
- Priority: Medium (Provisional).
- Escalation: L1 SOC Analyst to L2 SOC Analyst.
- Justification: Account discovery commands may be used to enumerate local user accounts and gather information about the target system.
- Recommended Actions:
  - Review the account discovery command and process creation event.
  - Identify the user who initiated the command.
  - Examine Sysmon Event ID 1 and associated process details.
  - Correlate the activity with other security events.
  - Verify whether the activity was authorized.
- Status: Controlled detection practical completed; further contextual investigation recommended.

## Incident 003 – PowerShell Encoded Command Execution

- Detection: Wazuh Rule 92057, Alert Level 12.
- Severity: High.
- Priority: High.
- Escalation: L1 SOC Analyst to L2 SOC Analyst.
- Justification: Encoded PowerShell commands can be used to conceal suspicious execution.
- Recommended Actions:
  - Review process creation events.
  - Examine command-line arguments and parent processes.
  - Correlate with endpoint activity.
  - Preserve Sysmon evidence.
- Status: Controlled detection test completed; no compromise established.

## Incident 004 – Windows Security Log Cleared

- Detection: Windows Event ID 1102.
- Severity: High (Provisional).
- Priority: High (Provisional).
- Escalation: L1 SOC Analyst to L2 SOC Analyst / Incident Response Team.
- Justification: Clearing Security logs may reduce visibility and conceal previous activity.
- Recommended Actions:
  - Identify the initiating user.
  - Review surrounding Security events.
  - Correlate with other suspicious activity.
  - Preserve available event evidence.
- Status: Controlled detection test documented; contextual investigation recommended.

## Incident 005 – Suspicious Remote Login (RDP)

- Detection: Windows Event ID 4624, Logon Type 10.
- Severity: Medium (Provisional).
- Priority: Medium (Provisional).
- Escalation: L1 SOC Analyst to L2 SOC Analyst if login authorization is uncertain or suspicious.
- Justification: Unexpected remote access may indicate unauthorized system access.
- Recommended Actions:
  - Verify the account and source IP.
  - Confirm whether the remote login was authorized.
  - Review related login and endpoint activity.
  - Escalate confirmed unauthorized access for incident response.
- Status: Controlled detection test documented; authorization verification recommended.

## SOC Incident Escalation Workflow

1. L1 SOC Analyst identifies and validates the alert.
2. L1 performs initial triage and collects evidence.
3. L1 assigns provisional severity and priority.
4. L1 escalates incidents requiring further investigation to L2.
5. L2 performs deeper investigation and recommends containment.
6. L3 / Incident Response Team handles advanced investigation and response when required.
7. Findings and response actions are documented.

## Severity and Priority Guidelines

- Critical: Immediate escalation for severe business impact or active compromise.
- High: Prompt escalation for significant security threats.
- Medium: Escalation when suspicious activity requires further investigation.
- Low: Routine monitoring or handling according to organizational procedures.

Severity and priority should be reassessed as new evidence becomes available.

## Summary

CyberSentinel X demonstrates the incident escalation process through five controlled SOC investigation exercises.

The register documents:
- Alert prioritization.
- Severity assessment.
- Escalation decisions.
- Recommended investigation and response actions.
- Incident documentation.

These exercises demonstrate the SOC Analyst's responsibility beyond alert detection, including investigation, communication, prioritization and escalation.
