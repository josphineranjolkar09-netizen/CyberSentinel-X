# Stage 3 — Automated Email Alert Notifications

## 1. Objective

The objective of this stage was to configure Wazuh to send automated email notifications when security alerts meet the configured severity threshold.

## 2. Environment

- Wazuh Manager: Wazuh 4.13.1
- Monitored Endpoint: Ubuntu Linux
- Attacker Machine: Kali Linux
- Mail Transfer Agent: Postfix
- Email Service: Gmail SMTP

## 3. Architecture and Workflow

The notification workflow is:

1. A security event occurs on the monitored Ubuntu endpoint.
2. The Wazuh agent forwards the event to the Wazuh manager.
3. Wazuh analyses the event and generates a security alert.
4. Wazuh mail daemon processes eligible alerts.
5. Postfix forwards the email through Gmail SMTP using TLS.
6. The notification is delivered to the configured Gmail inbox.

## 4. Configuration

### Wazuh Email Notification

Email notifications were enabled in `/var/ossec/etc/ossec.conf`.

The configuration included:

- Email notifications enabled.
- Local SMTP server configured as `localhost`.
- Sender and recipient email addresses configured.

### Alert Severity Threshold

The configured email alert threshold was set to level 5.

This allows eligible alerts with severity level 5 or higher to trigger email notifications, subject to Wazuh alert and email rules.

### Postfix SMTP Relay

Postfix was configured to relay outgoing email through Gmail SMTP.

Configuration details:

- SMTP server: `smtp.gmail.com`
- Port: 587
- TLS encryption enabled.
- SMTP authentication enabled.
- Gmail App Password used for authentication.

Sensitive credentials were stored locally and excluded from project documentation.

## 5. Practical Implementation

The following tasks were completed:

1. Installed Postfix and required mail utilities.
2. Configured Gmail SMTP relay authentication.
3. Verified outgoing email delivery.
4. Enabled Wazuh email notifications.
5. Configured the email alert threshold to level 5.
6. Validated the Wazuh configuration.
7. Restarted the Wazuh manager.
8. Generated SSH authentication failure events from Kali Linux against the monitored Ubuntu endpoint.

## 6. Verification and Results

The configuration and email notification workflow were successfully verified.

### Wazuh Alert Verification

- Rule ID: 5710
- Alert description: SSH attempt using a non-existent user.
- Severity level: 5
- Source IP: 192.168.180.132
- Monitored endpoint IP: 192.168.180.128
- Email notification: Enabled for the alert.

### Email Delivery Verification

Postfix logs confirmed successful message delivery through Gmail SMTP.

The SMTP server returned:

`status=sent (250 2.0.0 OK)`

The Wazuh security notification was also received in the configured Gmail inbox.

## 7. Outcome

Automated email notifications were successfully configured and tested.

The project can now notify the administrator about eligible security events without requiring continuous manual monitoring of alert logs.

## 8. Security Considerations

- Gmail App Passwords must remain confidential.
- SMTP authentication files must have restricted permissions.
- Credentials must never be uploaded to GitHub.
- Alert thresholds should be tuned to reduce unnecessary notifications.
- Production environments should use appropriate alert filtering and monitoring policies.

## 9. Conclusion

This stage successfully established automated email alert notifications using Wazuh, Postfix, and Gmail SMTP.

The successful delivery of an SSH authentication failure alert demonstrated the integration of security event detection with email-based notification.
