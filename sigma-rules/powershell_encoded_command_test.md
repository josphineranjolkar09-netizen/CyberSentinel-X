# PowerShell Encoded Command Test

**Project:** CyberSentinel X
**Purpose:** Generate encoded PowerShell activity to test the Suspicious PowerShell Encoded Command Sigma rule.

## PowerShell Test Script

```powershell
$command = "Write-Output 'CyberSentinel X Sigma Detection Test'"

$encoded = [Convert]::ToBase64String(
    [Text.Encoding]::Unicode.GetBytes($command)
)

powershell.exe -NoProfile -EncodedCommand $encoded
```

## Execution Output

```text
PS C:\WINDOWS\system32> $command = "Write-Output 'CyberSentinel X Sigma Detection Test'"
PS C:\WINDOWS\system32> $encoded = [Convert]::ToBase64String(
>>     [Text.Encoding]::Unicode.GetBytes($command)
>> )
PS C:\WINDOWS\system32> powershell.exe -NoProfile -EncodedCommand $encoded

CyberSentinel X Sigma Detection Test
```

## Expected Detection

- Sysmon Event ID: 1 – Process Creation
- Process: `powershell.exe`
- Command-line argument: `-EncodedCommand`
- Endpoint: `DESKTOP-STAU3TC`
- Wazuh alert rule: `92057`
- Wazuh alert level: 12

## Result

Successfully generated and executed a Base64-encoded PowerShell command. The activity was recorded by Sysmon and collected in Wazuh archives. The corresponding Wazuh alert was also verified.

The equivalent Lucene query matched the archived event, demonstrating the Sigma detection conditions against the collected telemetry.
