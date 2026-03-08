# ⚔️ AGGRESSIVE VULNERABILITY SCANNER - Web-Only Edition

## 🎯 Overview

A **DEEP PENETRATION TESTING** tool focused on **exploitable vulnerabilities** that can be actively tested and validated. This scanner emphasizes:

- **Payload-based detection** (actual exploitation attempts)
- **Weak points that can be exploited** 
- **Proof-of-concept validation**
- **40+ actively exploitable vulnerabilities**

## 🚀 QUICK START (2 Minutes)

### 1. Install
```bash
pip install -r requirements_aggressive.txt
```

### 2. Run
```bash
python3 aggressive_web.py
```

### 3. Access
```
Open browser: http://localhost:5000
```

### 4. Scan
- Enter target URL
- Click "INITIATE SCAN"
- Review exploitable vulnerabilities

---

## 🔍 EXPLOITABLE VULNERABILITIES (40+)

### CRITICAL (Immediate RCE/Data Access)

| ID | Vulnerability | Exploitation | CVSS |
|----|---|---|-----|
| E001 | SQL Injection (Login Bypass) | Direct database access, dump tables | 10.0 |
| E002 | Command Injection (RCE) | Execute arbitrary system commands | 9.8 |
| E003 | Path Traversal (File Read) | Read /etc/passwd, config files | 9.5 |
| E004 | XXE Injection | Extract any file from server | 9.3 |
| E005 | Remote Code Execution (Template) | Execute code in templates | 9.9 |
| E029 | Arbitrary File Upload (RCE) | Upload and execute shells | 9.3 |
| E031 | Server-Side Template Injection | Direct Python/Ruby code execution | 9.3 |

### HIGH (Data Access/Auth Bypass)

| ID | Vulnerability | Exploitation | CVSS |
|----|---|---|-----|
| E006 | LDAP Injection | Bypass authentication | 8.8 |
| E007 | NoSQL Injection | Bypass auth, extract data | 8.6 |
| E008 | SSRF (Internal Access) | Access internal services, cloud metadata | 9.1 |
| E009 | Insecure Deserialization | Code execution through objects | 8.1 |
| E010 | JWT Token Manipulation | Forge authentication tokens | 8.3 |
| E011 | Default Credentials | Direct login access | 8.5 |
| E012 | Weak Authentication | Brute force passwords | 8.2 |
| E014 | Reflected XSS | Steal user cookies/tokens | 7.1 |
| E015 | Stored XSS | Persistent credential theft | 8.2 |
| E017 | IDOR | Access unauthorized resources | 7.5 |
| E018 | Privilege Escalation | Gain admin access | 8.8 |
| E020 | Sensitive Data Exposure | Extract API keys, passwords | 7.5 |
| E023 | OS Command Injection (Blind) | Confirm RCE capability | 9.0 |
| E024 | SQL Injection (Blind Time-based) | Extract data from blind SQLi | 8.6 |
| E025 | SQL Injection (UNION-based) | Direct data extraction | 8.6 |
| E033 | Hardcoded Credentials (Source) | Direct credential access | 9.2 |
| E034 | API Endpoint Without Auth | Unauthorized data access | 8.5 |

---

## 🎯 HOW IT WORKS

### 1. **Parameter Discovery**
- Extracts all GET/POST parameters
- Finds hidden form fields
- Detects API endpoints in JavaScript

### 2. **Payload Injection**
- **SQL Injection**: 5+ payload types (Boolean, UNION, Time-based, etc.)
- **Command Injection**: Shell metacharacters and command chaining
- **Path Traversal**: Multiple encoding variations
- **XXE**: External entity expansion
- **Template Injection**: Jinja2, Freemarker, JSP, Thymeleaf
- **XSS**: Event handlers, protocol handlers, script injection
- **SSRF**: Internal IPs, cloud metadata, localhost services
- **JWT**: Algorithm confusion, signature bypass
- **Default Creds**: Common username/password combinations

### 3. **Validation**
- **Response Analysis**: SQL errors, command output, file contents
- **Time-Based**: Detects delays from SLEEP/pause commands
- **Error-Based**: Extracts data from error messages
- **Content Matching**: Looks for sensitive data in responses

### 4. **Evidence Collection**
- Stores actual payload used
- Records response evidence
- Links to vulnerable parameter/endpoint
- Provides exploitation method

---

## 💻 WEB INTERFACE FEATURES

### Dashboard
- **Real-time scanning** with progress bar
- **Live statistics** of findings
- **Severity-based organization** (Critical → Medium)

### Tabs
- **🔴 CRITICAL EXPLOITS** - Immediately exploitable
- **📋 ALL FINDINGS** - Complete vulnerability list
- **🎯 PAYLOADS** - Exact payloads that triggered vulnerabilities

### Export
- **JSON Export** - Full report with all details
- **Payload Export** - Copy payloads for manual testing

---

## 🎓 EXPLOITATION EXAMPLES

### SQL Injection (E001)
```
Payload: admin'--
Result: Logs in as admin without password
Usage: Bypass authentication, extract data
```

### Command Injection (E002)
```
Payload: ; whoami #
Result: Executes 'whoami' command
Usage: Remote code execution
```

### Path Traversal (E003)
```
Payload: ../../../../etc/passwd
Result: Reads /etc/passwd file
Usage: Access sensitive system files
```

### XXE Injection (E004)
```
Payload: <!ENTITY xxe SYSTEM "file:///etc/passwd">
Result: File content in response
Usage: Extract any file from server
```

### SSRF (E008)
```
Payload: http://169.254.169.254/latest/meta-data/
Result: AWS credential access
Usage: Cloud metadata exploitation
```

---

## 🔧 SCANNER SETTINGS

Edit `aggressive_scanner.py` to customize:

```python
# Increase/decrease timeout
scanner = AggressiveScanner(target, timeout=30)

# Adjust threading
findings = scanner.run_aggressive_scan(max_workers=15)

# Add custom payloads to database
```

---

## ⚠️ IMPORTANT NOTES

### Legal/Ethical
- ✅ **ONLY test systems you own or have explicit written permission**
- ✅ **Responsible disclosure** - Report findings, don't exploit
- ✅ **Respect terms of service** of bug bounty programs
- ❌ **NEVER** use for malicious purposes
- ❌ **NEVER** access data without authorization
- ❌ **NEVER** modify or delete data

### Safety
- This tool makes **actual exploitation attempts**
- May trigger **IDS/WAF alerts**
- Could **cause service disruption** (especially SSRF/XXE)
- **Rate limiting** may block the scan
- Always get **written permission** first

---

## 🔐 SECURITY CONSIDERATIONS

### Detection Evasion (Optional)
```python
# Add delays between requests
import time
time.sleep(2)

# Rotate user agents
headers = {'User-Agent': 'Mozilla/5.0...'}

# Use proxies
scanner.session.proxies = {'http': 'http://127.0.0.1:8080'}
```

### False Positives
- Some detections may be false positives
- Always **manually verify** findings
- Check response status codes
- Test with known payloads

---

## 📊 SCAN RESULTS INTERPRETATION

### Report Breakdown

**Total Vulnerabilities** - All findings found  
**CRITICAL** - Immediate RCE/auth bypass  
**HIGH RISK** - Data access/privilege escalation  
**Exploitable** - Can be validated/tested  
**CVSS Score** - Average severity (0-10)

### For Each Finding

```json
{
  "id": "E001",
  "name": "SQL Injection (Login Bypass)",
  "severity": "CRITICAL",
  "cvss": 10.0,
  "payload_used": "admin'--",
  "exploitation": "Login bypass, data extraction",
  "evidence": "SQL error detected in response",
  "url": "http://target.com/login?user=admin'--"
}
```

---

## 🎯 USAGE WORKFLOW

### 1. **Reconnaissance**
```bash
python3 aggressive_web.py
# Open http://localhost:5000
# Enter target URL
```

### 2. **Aggressive Scanning**
```bash
# Click "INITIATE SCAN"
# Wait for completion (2-5 minutes typically)
```

### 3. **Analysis**
```bash
# Review CRITICAL EXPLOITS tab first
# Check evidence for each finding
# Note payloads that worked
```

### 4. **Validation**
```bash
# Manually test payloads against target
# Verify false positives
# Document exploitation steps
```

### 5. **Reporting**
```bash
# Export JSON report
# Include payloads used
# Add manual validation notes
```

---

## 🚨 WHAT THIS SCANS FOR

### Authentication
- Default credentials (admin:admin, root:root, etc.)
- Weak password reset tokens
- JWT signature bypass
- Session fixation
- Privilege escalation paths

### Injection
- SQL (5 types: Boolean, UNION, Time-based, Error-based, Blind)
- Command (OS command chaining)
- LDAP (directory service injection)
- NoSQL (MongoDB operators)
- XXE (XML entity expansion)

### File Access
- Path traversal (../../../etc/passwd)
- File upload RCE (shell.php)
- Backup file exposure
- Zip slip vulnerabilities

### Web Vulnerabilities
- XSS (Reflected, Stored, DOM)
- CSRF (state-changing actions)
- CORS misconfiguration
- SSRF (server-side request forgery)
- Open redirects

### API/Logic
- IDOR (direct resource enumeration)
- Missing authentication
- GraphQL introspection
- Logic bombs (negative amounts, zero prices)

### Code Injection
- Template injection (Jinja2, Freemarker, etc.)
- Expression language injection
- Remote code execution variants

---

## 📈 PERFORMANCE

Typical scan times:
- **Small site** (5-10 pages): 30-60 seconds
- **Medium site** (20-50 pages): 2-3 minutes  
- **Large site** (100+ pages): 5-10 minutes

Adjustments:
```python
# Faster (less thorough)
scanner = AggressiveScanner(target, timeout=5)
scanner.run_aggressive_scan(max_workers=3)

# Slower (more thorough)
scanner = AggressiveScanner(target, timeout=30)
scanner.run_aggressive_scan(max_workers=15)
```

---

## 🔄 INTEGRATION

### With Burp Suite
1. Run scanner on target
2. Export findings to JSON
3. Import into Burp collaborator
4. Validate with Burp intruder

### With Manual Testing
1. Get payloads from "PAYLOADS" tab
2. Use in Burp Suite/OWASP ZAP
3. Manually test each parameter
4. Verify exploitation

### Automation
```bash
#!/bin/bash
target="https://example.com"
python3 aggressive_web.py &
sleep 2
curl -X POST http://localhost:5000/api/scan/start \
  -H "Content-Type: application/json" \
  -d "{\"target\":\"$target\"}"
```

---

## 🎓 LEARNING RESOURCES

### Vulnerability Guides
- **SQL Injection**: https://owasp.org/www-community/attacks/SQL_Injection
- **Command Injection**: https://owasp.org/www-community/attacks/Command_Injection
- **XXE**: https://owasp.org/www-community/attacks/XML_External_Entity_(XXE)_Processing
- **SSRF**: https://owasp.org/www-community/attacks/Server-Side_Request_Forgery

### Payload Resources
- SecLists: https://github.com/danielmiessler/SecLists
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings
- OWASP Testing Guide: https://owasp.org/www-project-web-security-testing-guide/

---

## 🆘 TROUBLESHOOTING

### "No vulnerabilities found"
- Target may be well-secured
- WAF/IDS may be blocking requests
- Try increasing timeout value
- Check if site is accessible

### "Port 5000 in use"
```bash
# Find and kill process
lsof -i :5000
kill -9 <PID>

# Or change port in aggressive_web.py
app.run(port=8080)
```

### "Connection timeout"
- Target may be down
- Firewall blocking access
- Increase timeout in code
- Check network connectivity

### "SSL certificate errors"
```python
# Already disabled by default
# If needed, scanner skips SSL verification
```

---

## 📝 REPORT FORMAT

```json
{
  "target": "https://example.com",
  "scan_date": "2024-01-15T10:30:00",
  "total_vulnerabilities": 12,
  "critical": 3,
  "high": 5,
  "medium": 4,
  "exploitable": 8,
  "avg_cvss": 8.2,
  "findings": [
    {
      "id": "E001",
      "name": "SQL Injection (Login Bypass)",
      "severity": "CRITICAL",
      "cvss": 10.0,
      "payload_used": "admin'--",
      "exploitation": "Login bypass, data extraction",
      "evidence": "SQL error detected",
      "url": "http://target.com/login"
    }
  ],
  "high_priority": [...]
}
```

---

## ✨ KEY DIFFERENCES FROM PASSIVE SCANNERS

- ✅ **Active exploitation attempts** (not just detection)
- ✅ **Payload-based validation** (confirms actual vulnerability)
- ✅ **Evidence collection** (actual proof)
- ✅ **Time-based detection** (blind SQLi, command injection)
- ✅ **Multi-technique verification** (boolean, UNION, error-based)
- ✅ **Focus on exploitable flaws** (not just misconfigurations)

---

## 🎉 YOU'RE READY!

### Quick Start Again:
```bash
pip install -r requirements_aggressive.txt
python3 aggressive_web.py
# Open: http://localhost:5000
```

### Next Steps:
1. Scan your own test application
2. Review critical findings
3. Manually verify payloads
4. Use in bug bounty program
5. Always get written permission first!

---

**Version**: 1.0 (Aggressive Edition)  
**Focus**: Exploitable Vulnerabilities  
**Interface**: Web-Only  
**Payloads**: 40+ Unique Exploitation Methods  
**Scope**: Deep Penetration Testing  

---

⚠️ **LEGAL REMINDER**: This tool performs ACTIVE exploitation attempts. Only use on systems you own or have explicit written permission to test. Unauthorized testing is illegal.

---

🚀 **HAPPY HUNTING!** Find and fix those vulnerabilities responsibly.
