# Practical 5: Threat Intelligence Using VirusTotal

## 1. Objective

To understand how VirusTotal is used for threat intelligence and investigate
a file using its hash, antivirus detection results, technical properties,
history, filenames, and relationships.

## 2. Tool Used

**VirusTotal:** An online threat intelligence and malware analysis platform.

Website: https://www.virustotal.com/

VirusTotal helps security analysts investigate:
- File hashes and suspicious files
- IP addresses
- Domains
- URLs
- Malware detection results
- Related threat indicators

## 3. Practical Overview

This practical used the EICAR antivirus test file SHA-256 hash to demonstrate
file hash investigation without uploading a file.

### Test Sample

- Sample: EICAR Antivirus Test File
- Indicator Type: SHA-256
- File Size: 68 bytes

### File Hashes

| Hash Type | Value |
|---|---|
| MD5 | 44d88612fea8a8f36de82e1278abb02f |
| SHA-1 | 3395856ce81f2b7382dee72602f798b642f14140 |
| SHA-256 | 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f |

## 4. Investigation Procedure

### 4.1 Detection Analysis

Searched the SHA-256 hash in VirusTotal.

Observed results:
- Multiple antivirus vendors identified the EICAR test signature.
- Some vendors classified the sample as malicious.
- Some vendors explicitly identified it as an antivirus test file.
- Some vendors reported the sample as undetected.
- Some antivirus engines returned timeout results.

**SOC Observation:**

Different security vendors may classify the same sample differently.
Detection results must be interpreted in context.

EICAR is a harmless antivirus test file, not actual malware.

### 4.2 Basic Properties

Collected the following technical information:

- MD5, SHA-1 and SHA-256 hashes
- SSDEEP and TLSH similarity hashes
- File type: PowerShell (as identified by VirusTotal)
- File size: 68 bytes
- Magic identification: EICAR virus test files
- TrID identification: EICAR antivirus test file (100%)
- Magika identification: PowerShell

**SOC Observation:**

File hashes help identify samples independently of their filenames.
Similarity hashes can help investigate related files.

### 4.3 History Analysis

Recorded the VirusTotal history:

| Field | Value |
|---|---|
| First Seen in the Wild | 2012-06-14 17:16:14 UTC |
| First Submission | 2006-05-22 12:42:02 UTC |
| Last Submission | 2026-12-01 05:04:14 UTC |
| Last Analysis | 2026-12-01 04:54:23 UTC |

**SOC Observation:**

History information helps analysts understand when a sample was first
submitted, when it was last analyzed, and its recorded appearance history.

### 4.4 Names Analysis

Observed filenames associated with the sample:

- eicar.com
- eicar.com-34887
- eicar.com-30374
- eicar.com-26072
- eicar.com-21756
- eicar.com.txt
- eicar.com-17429
- Invoice_INV-4471.html
- eicar.com-13052
- z.bin

**SOC Observation:**

The same file can appear under different filenames.
Filenames alone cannot reliably establish file identity.
Hash comparison provides a more reliable way to identify identical content.

### 4.5 Relations Analysis

The VirusTotal Relations section displayed:

| Relationship | Records displayed |
|---|---:|
| Contacted Domains | 30 |
| Contacted IP Addresses | 110 |
| Execution Parents | Approximately 4.1K |
| PE Resource Parents | 100 |
| Dropped Files | 84 |

**SOC Observation:**

- Contacted Domains help investigate associated domain activity.
- Contacted IP Addresses support network indicator investigation.
- Execution Parents provide related execution context.
- PE Resource Parents show executable resource relationships.
- Dropped Files provide related file investigation leads.

These relationships must not automatically be interpreted as proof that
the EICAR sample itself contacted, executed, or dropped every listed item.
They should be validated using relevant endpoint and network evidence.

## 5. SOC Investigation Workflow

1. Receive a suspicious file alert.
2. Obtain its SHA-256 hash.
3. Search the hash in VirusTotal.
4. Review antivirus vendor detections.
5. Examine technical file properties.
6. Review submission and analysis history.
7. Investigate associated filenames.
8. Examine related domains, IP addresses and files.
9. Correlate findings with Wazuh and endpoint/network logs.
10. Document findings and determine the appropriate response.

## 6. Key Learning Outcomes

- Understood the purpose of threat intelligence.
- Learned file hash-based investigation.
- Interpreted antivirus vendor detection results.
- Examined file metadata and identification.
- Understood submission history and associated filenames.
- Investigated domain, IP and file relationships.
- Learned how VirusTotal supports SOC investigations.

## 7. Evidence Screenshots

All practical screenshots are stored in `evidence/virustotal/`.

| Screenshot | Description |
|---|---|
| VirusTotal_EICAR_File_Detection.png | Antivirus vendor detection results |
| VirusTotal_EICAR_File_Basic_Properties.png | File hashes and technical properties |
| VirusTotal_EICAR_File_History.png | File submission and analysis history |
| VirusTotal_EICAR_File_Names.png | Associated filenames |
| VirusTotal_EICAR_File_Relations.png | Related domains, IPs and files |

## 8. Conclusion

Successfully completed a VirusTotal threat intelligence investigation
using the EICAR antivirus test file.

The practical demonstrated how SOC analysts use file hashes, antivirus
detection results, metadata, history and relationships to investigate
potential threats.

VirusTotal findings provide valuable intelligence but should be correlated
with SIEM, endpoint and network evidence before making incident decisions.
