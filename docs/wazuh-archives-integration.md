# Wazuh Archives Integration with Elasticsearch

## 1. Objective

To configure Wazuh Archives to collect and store raw security events and forward them to Elasticsearch through Filebeat, making them searchable in the Wazuh Dashboard.

## 2. Environment

| Component | Configuration |
|---|---|
| Wazuh Manager | Ubuntu VM |
| Wazuh Version | 4.13.1 |
| Elasticsearch | 7.10.2 |
| Log Forwarder | Filebeat |
| Windows Agent | DESKTOP-STAU3TC |
| Agent ID | 002 |
| Dashboard | Wazuh Dashboard |

## 3. Configuration

### 3.1 Enable JSON Archives

Configuration file:

`/var/ossec/etc/ossec.conf`

Enabled JSON archive logging:

```xml
<logall_json>yes</logall_json>
```

This allows Wazuh to store collected events in JSON format.

### 3.2 Enable Filebeat Archive Forwarding

Configuration file:

`/etc/filebeat/filebeat.yml`

Enabled archive forwarding:

```yaml
archives:
  enabled: true
```

The existing alerts forwarding configuration was preserved.

### 3.3 Elasticsearch Connectivity

Filebeat output connectivity was tested:

```bash
sudo filebeat test output -e
```

Result:
- Elasticsearch connection successful.
- TLS handshake successful.
- Elasticsearch version detected: 7.10.2.

## 4. Elasticsearch Index Pattern

Created the following index pattern in Dashboard Management → Index Patterns:

```text
wazuh-archives-*
```

Selected `timestamp` as the time field.

## 5. Verification

Verified archive events through:

Wazuh Dashboard → Discover → `wazuh-archives-*`

Confirmed archive index:

```text
wazuh-archives-4.x-2026.11.19
```

### Sample Windows Event

| Field | Observed Value |
|---|---|
| Agent Name | DESKTOP-STAU3TC |
| Agent ID | 002 |
| Event ID | 2 |
| Channel | System |
| Provider | Microsoft-Windows-IsolatedUserMode |
| Severity | INFORMATION |
| Decoder | windows_eventchannel |
| Input Type | log |

Sample event message:

```text
Secure Trustlet Id 6 and Pid 14748 stopped
with status STATUS_SUCCESS.
```

This confirms that a Windows event was collected, archived, indexed in Elasticsearch, and displayed in Discover.

## 6. Evidence

Screenshot:

`evidence/wazuh-archives-index-pattern.png`

The screenshot demonstrates the archive index and successfully indexed Windows event.

## 7. Outcome

Successfully configured and verified Wazuh Archives integration with Elasticsearch using Filebeat.

The SOC monitoring environment can now search archived events separately from security alerts, supporting deeper event investigation and troubleshooting.

**Status: Completed**
