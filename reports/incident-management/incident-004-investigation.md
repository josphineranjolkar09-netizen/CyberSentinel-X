# Incident 004 – Windows Security Log Cleared

## 1. Incident Identification
- Incident ID: 004
- Detection Platform: Wazuh SIEM
- Detection Rule ID: 63103
- Detection Rule: Windows Security Log Cleared
- Windows Event ID: 1102
- Detection Date: 06 December 2026 (verify against original evidence)
- Affected Host: DESKTOP-STAU3TC
- Agent ID: 002
- Event Source: Windows Security Log

## 2. Alert Description
Windows Security Event ID 1102 indicates that the Windows Security audit log was cleared. This activity may be associated with attempts to remove evidence of previous system activity.

## 3. Investigation Findings
- Event: Security audit log cleared.
- Event ID: 1102
- Detection Status: Previously detected during the controlled SOC practical.
- Original event timestamp and initiating user: To be verified from captured evidence.
- Related suspicious activity: Requires correlation with surrounding security events.

## 4. MITRE ATT&CK Mapping
- Tactic: Defense Evasion
- Technique: T1070.001
- Technique Name: Clear Windows Event Logs

## 5. Analyst Assessment
Clearing Windows Security logs is a security-relevant activity because it can reduce visibility into previous system events.

The event was generated during a controlled SOC detection practical. The available evidence does not establish malicious intent or system compromise.

## 6. Response and Escalation
- Alert reviewed as a security-relevant event.
- Event ID 1102 identified.
- Existing detection evidence preserved.
- Severity: High (provisional).
- Priority: High (provisional).
- Escalation: Recommend escalation to L2 SOC Analyst / Incident Response Team for contextual investigation.
- Recommended actions: Verify the initiating user, review surrounding Security events, check for other suspicious activity, and preserve available logs.
- In a real environment, escalation should follow organizational incident response procedures.

## 7. Evidence
- Existing practical screenshot: Wazuh_Windows_Security_Log_Cleared_Event1102.png
- Original alert JSON: To be attached if recovered.
- Detection Rule: 63103

## 8. Final Status
Controlled detection practical completed.
Incident investigation documented.
Further contextual investigation recommended before closing a real-world incident.
