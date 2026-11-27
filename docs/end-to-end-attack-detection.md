# End-to-End Attack Detection and Validation

## 1. Objective

The objective of this validation was to test whether security-related events generated on the monitored Ubuntu Agent could be collected, forwarded to the Wazuh Manager, analyzed, and displayed as centralized security alerts.

Three controlled scenarios were performed to validate endpoint monitoring, application security logging, and custom detection rules.

## 2. Lab Environment

| Component | Details |
|---|---|
| SIEM Platform | Wazuh 4.13.1 |
| Wazuh Manager | Ubuntu - `192.168.180.130` |
| Wazuh Agent | Ubuntu - `192.168.180.128` |
| Agent Name | `josphine-ubuntu` |
| Testing System | Kali Linux - `192.168.180.132` |
| Web Application | PHP application |
| Application URL | `http://192.168.180.128:8080` |

## 3. Detection Architecture

1. A controlled security test is initiated from Kali Linux or the local web application.
2. The Ubuntu Agent generates or records the corresponding security event.
3. The Wazuh Agent collects the relevant log entry.
4. The event is forwarded to the Wazuh Manager.
5. Wazuh decoders and detection rules analyze the event.
6. A centralized alert is generated and made available for investigation.

## 4. Scenario 1 - SSH Failed Login Detection

### Objective

Validate Wazuh detection of repeated failed SSH authentication attempts against the monitored Ubuntu Agent.

### Test Execution

From Kali Linux, an SSH connection was attempted using a non-existent test username:

`ssh soc_test_user@192.168.180.128`

The authentication attempts failed, and the SSH connection was closed.

### Detection and Results

The Agent recorded the failed authentication activity in `/var/log/auth.log`.

The Wazuh Manager generated the following alerts:

| Rule ID | Level | Description |
|---|---:|---|
| 5710 | 5 | Attempt to login using a non-existent user |
| 5503 | 5 | PAM: User login failed |
| 2502 | 10 | User missed the password more than one time |

The repeated authentication activity was associated with MITRE ATT&CK technique T1110 - Brute Force.

**Result:** Successful detection and centralized reporting of the controlled SSH authentication failures.

**Evidence:** `evidence/screenshots/attack-01-ssh-wazuh-alert.png`

## 5. Scenario 2 - SQL Injection-Style Login Attempt

### Objective

Validate application authentication logging and centralized collection of failed-login audit events.

### Test Execution

A controlled SQL injection-style input was submitted to the PHP login endpoint.

The application rejected the authentication attempt and returned:

`Invalid username or password.`

No authentication bypass occurred.

### Detection and Results

The application generated the audit message:

`A09 audit: Failed login attempt.`

The Wazuh Agent collected the PHP application log, and the Manager generated this alert:

| Field | Result |
|---|---|
| Rule ID | 2501 |
| Alert Level | 5 |
| Description | syslog: User authentication failure |
| Agent | josphine-ubuntu |
| Log Source | `php-server.log` |

**Result:** Successful centralized detection of the application's failed-authentication audit event.

**Validation limitation:** Wazuh detected the failed-login audit event, not the SQL injection payload itself. The application did not record the submitted payload as a separate security event.

**Evidence:** `evidence/screenshots/attack-02-sqli-wazuh-alert.png`

## 6. Scenario 3 - Rejected File Upload Detection

### Objective

Validate application-level file-upload rejection logging and a custom Wazuh detection rule.

### Test Execution

A harmless text file named `soc-test.php` was submitted to the application's fixed upload endpoint.

The file contained no executable code.

The application rejected the upload and returned:

`File type not allowed.`

### Custom Logging and Detection

The application was configured to record rejected file-upload attempts in its PHP server log.

A custom Wazuh decoder was created:

- Decoder name: `soc-upload-rejected`
- Log source: `php-server.log`

A custom Wazuh rule was configured:

| Field | Value |
|---|---|
| Rule ID | 100105 |
| Alert Level | 8 |
| Description | SOC: Rejected file upload - disallowed extension |
| Groups | `local`, `web`, `application_security`, `file_upload` |

The Wazuh Manager successfully generated the custom alert after the test was repeated.

**Result:** Successful detection of the rejected upload event through application logging, a custom decoder, and a custom Wazuh rule.

**Evidence:** `evidence/screenshots/attack-03-upload-wazuh-alert.png`

## 7. Overall Validation Results

| Scenario | Detection Status | Outcome |
|---|---|---|
| SSH failed login | Successful | Wazuh generated authentication alerts |
| SQL injection-style login attempt | Successful audit-event collection | Failed-login event detected; payload not specifically classified |
| Rejected file upload | Successful | Custom decoder and rule generated a Level 8 alert |

All three scenarios demonstrated that security events could be collected by the Wazuh Agent and analyzed centrally by the Wazuh Manager.

## 8. Security Observations and Limitations

- The SSH test demonstrated detection of controlled failed authentication attempts; it was not a large-scale brute-force exercise.
- The SQL injection-style test did not bypass authentication. The generated alert represented a failed-login audit event, not confirmed SQL injection detection.
- The file-upload test used harmless content and demonstrated rejection of a disallowed file extension.
- Detection and alert generation do not automatically prevent attacks.
- The results represent controlled lab validation and should not be interpreted as proof that every attack technique is detected.

## 9. Conclusion

The end-to-end validation demonstrated centralized monitoring and security-event detection using Wazuh.

The project successfully integrated Linux authentication logs, PHP application audit logs, custom decoders, and custom detection rules.

These tests demonstrate practical experience with security event collection, alert analysis, custom rule development, and incident-detection validation in a controlled SOC lab environment.
