# Incident 003 – PowerShell Encoded Command Execution

## 1. Incident Identification
- Incident ID: 003
- Detection Platform: Wazuh SIEM
- Alert Rule ID: 92057
- Alert Level: 12
- Detection Date: 08 December 2026
- Affected Host: DESKTOP-STAU3TC
- Agent ID: 002
- Event Source: Sysmon
- Windows Event ID: 1 (Process Creation)

## 2. Alert Description
Wazuh detected PowerShell spawning another PowerShell process that executed a Base64-encoded command.

## 3. Investigation Findings
- Process: powershell.exe
- Execution Parameter: -EncodedCommand
- User Account: DESKTOP-STAU3TC\HITEC
- Integrity Level: High
- Parent Process: powershell.exe
- Test Marker: SOC_Incident_003_Test
- Detection Status: Successfully detected by Wazuh.

## 4. MITRE ATT&CK Mapping
- Tactic: Execution
- Technique: T1059.001
- Technique Name: PowerShell

## 5. Analyst Assessment
The alert was generated during a controlled SOC detection test. The encoded command contained a predefined test marker. Wazuh successfully detected the activity and generated a Level 12 alert.

This confirms the effectiveness of the PowerShell encoded-command detection and monitoring configuration.

## 6. Response and Escalation
- Alert reviewed and validated.
- Relevant endpoint and process information examined.
- Alert evidence exported and preserved.
- No malicious activity or compromise is established by this controlled test.
- In a real environment, suspicious encoded PowerShell execution should be investigated further and escalated according to organizational incident response procedures.

## 7. Evidence
- File: incident-003-alert-evidence.json
- Source: /var/ossec/logs/alerts/alerts.json
- Detection Rule: 92057

## 8. Final Status
Controlled detection test completed successfully.
Incident investigation documented.
EOF
