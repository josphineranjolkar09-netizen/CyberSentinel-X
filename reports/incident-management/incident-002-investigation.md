# Incident 002 – Multiple SSH Failed Login Attempts

## 1. Alert Details
- SIEM: Wazuh 4.13.1
- Custom Rule ID: 100601
- Alert Level: 10
- Detection: Multiple SSH failed login attempts
- Source IP: 192.168.180.132
- Target IP: 192.168.180.128
- Target Agent: josphine-ubuntu
- Username: FakeSOCUser
- MITRE ATT&CK: T1110.001 – Password Guessing

## 2. Alert Triage
Wazuh generated a Level 10 alert after correlating five or more SSH authentication failures within 300 seconds from the same source IP.

The alert was reviewed and prioritized for investigation.

## 3. Incident Investigation
- Examined Wazuh authentication events.
- Identified repeated failed SSH login attempts.
- Verified the source IP address as 192.168.180.132.
- Confirmed the target Ubuntu agent as josphine-ubuntu.
- Identified the attempted username as FakeSOCUser.
- Confirmed that the activity was generated during an authorized lab test.

## 4. Incident Classification
Benign authorized security testing.

## 5. Escalation Decision
Escalation was not required because the activity originated from our authorized Kali Linux testing environment.

## 6. Evidence
- Wazuh alert: incident-002-alert-evidence.json
- Custom detection rule: wazuh-rules/multiple_failed_ssh_logins.xml

## 7. Incident Closure
Final Status: Closed – Authorized Lab Activity.

Outcome: Successfully demonstrated SSH brute-force detection, alert triage, investigation, escalation decision-making and incident reporting using Wazuh.
