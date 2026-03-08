#!/usr/bin/env python3
"""
AGGRESSIVE Web Vulnerability Scanner - Web Interface
Advanced exploitation-focused interface with payload testing
"""

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from aggressive_scanner import AggressiveScanner
from datetime import datetime
import json
import uuid
from threading import Thread
import os

app = Flask(__name__)
CORS(app)

# Aggressive scan results storage
scan_results = {}
scan_status = {}

@app.route('/')
def index():
    """Serve aggressive scanning interface"""
    return render_template_string(AGGRESSIVE_UI)

@app.route('/api/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({'status': 'active', 'timestamp': datetime.now().isoformat()})

@app.route('/api/scan/start', methods=['POST'])
def start_scan():
    """Start aggressive exploitation scan"""
    data = request.json
    target = data.get('target', '').strip()
    
    if not target:
        return jsonify({'error': 'Target URL required'}), 400
    
    if not target.startswith(('http://', 'https://')):
        target = 'https://' + target
    
    scan_id = str(uuid.uuid4())
    scan_status[scan_id] = {
        'status': 'scanning',
        'target': target,
        'started': datetime.now().isoformat(),
        'progress': 0
    }
    
    def run_scan():
        try:
            scanner = AggressiveScanner(target)
            
            # Run aggressive scan
            findings = scanner.run_aggressive_scan(max_workers=10)
            report = scanner.get_report()
            
            scan_results[scan_id] = report
            scan_status[scan_id]['status'] = 'complete'
            scan_status[scan_id]['progress'] = 100
            
        except Exception as e:
            scan_status[scan_id]['status'] = 'error'
            scan_status[scan_id]['error'] = str(e)
    
    thread = Thread(target=run_scan, daemon=True)
    thread.start()
    
    return jsonify({
        'scan_id': scan_id,
        'status': 'initiated',
        'message': f'Aggressive scan started on {target}'
    }), 202

@app.route('/api/scan/status/<scan_id>', methods=['GET'])
def get_status(scan_id):
    """Get scan status"""
    if scan_id not in scan_status:
        return jsonify({'error': 'Scan not found'}), 404
    
    return jsonify(scan_status[scan_id])

@app.route('/api/scan/results/<scan_id>', methods=['GET'])
def get_results(scan_id):
    """Get scan results"""
    if scan_id not in scan_results:
        if scan_id not in scan_status:
            return jsonify({'error': 'Scan not found'}), 404
        
        if scan_status[scan_id]['status'] != 'complete':
            return jsonify({'error': 'Scan still running'}), 202
        
        return jsonify({'error': 'No results'}), 404
    
    return jsonify(scan_results[scan_id])

@app.route('/api/exploits/<vuln_id>', methods=['GET'])
def get_exploit_info(vuln_id):
    """Get detailed exploit information"""
    scanner = AggressiveScanner('https://example.com')
    vuln = scanner.vulndb.get_vulnerability(vuln_id)
    
    if not vuln:
        return jsonify({'error': 'Vulnerability not found'}), 404
    
    return jsonify({
        'id': vuln[0],
        'name': vuln[1],
        'category': vuln[2],
        'severity': vuln[3],
        'cvss': vuln[4],
        'payloads': vuln[5].split('\n') if vuln[5] else [],
        'detection': vuln[6],
        'exploitation': vuln[7]
    })

@app.route('/api/export/<scan_id>', methods=['GET'])
def export_report(scan_id):
    """Export detailed exploitation report"""
    if scan_id not in scan_results:
        return jsonify({'error': 'Scan not found'}), 404
    
    report = scan_results[scan_id]
    return jsonify(report)

# AGGRESSIVE DARK THEMED UI
AGGRESSIVE_UI = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚔️ AGGRESSIVE Vulnerability Scanner</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Courier New', monospace;
            background: #0a0e27;
            color: #00ff41;
            overflow-x: hidden;
        }
        
        /* Animated grid background */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: 
                linear-gradient(0deg, transparent 24%, rgba(255, 0, 170, 0.05) 25%, rgba(255, 0, 170, 0.05) 26%, transparent 27%, transparent 74%, rgba(255, 0, 170, 0.05) 75%, rgba(255, 0, 170, 0.05) 76%, transparent 77%, transparent),
                linear-gradient(90deg, transparent 24%, rgba(255, 0, 170, 0.05) 25%, rgba(255, 0, 170, 0.05) 26%, transparent 27%, transparent 74%, rgba(255, 0, 170, 0.05) 75%, rgba(255, 0, 170, 0.05) 76%, transparent 77%, transparent);
            background-size: 50px 50px;
            z-index: 0;
            pointer-events: none;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px;
            position: relative;
            z-index: 1;
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
            padding: 30px;
            border: 2px solid #ff0055;
            background: linear-gradient(135deg, rgba(255, 0, 85, 0.1) 0%, rgba(0, 255, 200, 0.1) 100%);
            border-radius: 5px;
            box-shadow: 0 0 20px rgba(255, 0, 85, 0.3);
        }
        
        .header h1 {
            font-size: 3em;
            margin-bottom: 10px;
            text-shadow: 0 0 10px #ff0055;
            color: #00ff41;
            letter-spacing: 3px;
        }
        
        .header p {
            font-size: 1.2em;
            color: #00ffcc;
            text-shadow: 0 0 5px #00ffcc;
        }
        
        .card {
            background: rgba(20, 20, 40, 0.8);
            border: 2px solid #00ff41;
            border-radius: 5px;
            padding: 25px;
            margin-bottom: 25px;
            box-shadow: 0 0 15px rgba(0, 255, 65, 0.2);
            backdrop-filter: blur(10px);
        }
        
        .card h2 {
            color: #ff0055;
            margin-bottom: 20px;
            font-size: 1.8em;
            text-shadow: 0 0 10px #ff0055;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 10px;
            color: #00ffcc;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 2px;
        }
        
        input[type="text"], input[type="url"] {
            width: 100%;
            padding: 15px;
            border: 2px solid #00ff41;
            background: rgba(0, 0, 0, 0.5);
            color: #00ff41;
            border-radius: 3px;
            font-size: 1.1em;
            transition: all 0.3s;
            font-family: 'Courier New', monospace;
        }
        
        input[type="text"]:focus, input[type="url"]:focus {
            outline: none;
            border-color: #ff0055;
            box-shadow: 0 0 15px rgba(255, 0, 85, 0.5);
        }
        
        .button-group {
            display: flex;
            gap: 15px;
            margin-top: 20px;
        }
        
        button {
            padding: 15px 30px;
            border: 2px solid #00ff41;
            background: rgba(0, 255, 65, 0.1);
            color: #00ff41;
            border-radius: 3px;
            font-size: 1.1em;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s;
            text-transform: uppercase;
            letter-spacing: 2px;
            font-family: 'Courier New', monospace;
        }
        
        button:hover {
            background: rgba(0, 255, 65, 0.3);
            box-shadow: 0 0 20px rgba(0, 255, 65, 0.5);
        }
        
        button:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }
        
        .status {
            margin-top: 20px;
            padding: 15px;
            border: 2px solid #ff0055;
            background: rgba(255, 0, 85, 0.1);
            border-radius: 3px;
            display: none;
        }
        
        .status.active {
            display: block;
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { box-shadow: 0 0 15px rgba(255, 0, 85, 0.3); }
            50% { box-shadow: 0 0 30px rgba(255, 0, 85, 0.6); }
        }
        
        .progress {
            width: 100%;
            height: 25px;
            background: rgba(0, 0, 0, 0.5);
            border: 2px solid #00ff41;
            border-radius: 3px;
            overflow: hidden;
            margin-top: 10px;
        }
        
        .progress-bar {
            height: 100%;
            background: linear-gradient(90deg, #ff0055, #00ff41, #00ffcc);
            width: 0%;
            transition: width 0.3s;
            box-shadow: 0 0 10px rgba(0, 255, 65, 0.5);
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin: 20px 0;
        }
        
        .stat-box {
            border: 2px solid #00ff41;
            padding: 20px;
            border-radius: 3px;
            text-align: center;
            background: rgba(0, 255, 65, 0.05);
        }
        
        .stat-box .label {
            color: #00ffcc;
            font-size: 0.9em;
            text-transform: uppercase;
        }
        
        .stat-box .value {
            font-size: 2.5em;
            color: #ff0055;
            font-weight: bold;
            text-shadow: 0 0 10px #ff0055;
        }
        
        .vulnerability-item {
            border: 2px solid #ff0055;
            padding: 15px;
            margin: 15px 0;
            border-radius: 3px;
            background: rgba(255, 0, 85, 0.05);
        }
        
        .vulnerability-item h4 {
            color: #ff0055;
            margin-bottom: 10px;
            text-transform: uppercase;
        }
        
        .vulnerability-item p {
            color: #00ff41;
            margin: 8px 0;
            font-size: 0.95em;
        }
        
        .severity-critical {
            border-left: 5px solid #ff0055;
            box-shadow: 0 0 15px rgba(255, 0, 85, 0.3);
        }
        
        .severity-high {
            border-left: 5px solid #ffaa00;
        }
        
        .severity-medium {
            border-left: 5px solid #00ffcc;
        }
        
        .payload {
            background: rgba(0, 0, 0, 0.8);
            padding: 10px;
            border-left: 3px solid #00ff41;
            margin: 8px 0;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            overflow-x: auto;
            color: #00ff41;
        }
        
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #00ff41;
            border-top: 3px solid transparent;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .alert {
            padding: 15px;
            border-radius: 3px;
            margin: 15px 0;
            border: 2px solid;
        }
        
        .alert-error {
            border-color: #ff0055;
            background: rgba(255, 0, 85, 0.1);
            color: #ff0055;
        }
        
        .alert-success {
            border-color: #00ff41;
            background: rgba(0, 255, 65, 0.1);
            color: #00ff41;
        }
        
        .results {
            display: none;
        }
        
        .results.show {
            display: block;
        }
        
        .tabs {
            display: flex;
            gap: 10px;
            margin: 20px 0;
            border-bottom: 2px solid #00ff41;
        }
        
        .tab-btn {
            padding: 10px 20px;
            border: none;
            background: transparent;
            color: #00ff41;
            cursor: pointer;
            border-bottom: 3px solid transparent;
            transition: all 0.3s;
        }
        
        .tab-btn.active {
            border-bottom-color: #ff0055;
            color: #ff0055;
        }
        
        .tab-content {
            display: none;
        }
        
        .tab-content.active {
            display: block;
        }
        
        .scan-history {
            margin-top: 20px;
        }
        
        .history-item {
            background: rgba(0, 255, 65, 0.05);
            padding: 12px;
            margin: 8px 0;
            border-left: 3px solid #00ff41;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .history-item:hover {
            background: rgba(0, 255, 65, 0.15);
            box-shadow: 0 0 10px rgba(0, 255, 65, 0.3);
        }
        
        .footer {
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            color: #00ffcc;
            border-top: 2px solid #00ff41;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>⚔️ AGGRESSIVE SCANNER</h1>
            <p>Deep Exploitation Testing • Payload-Based Detection • Weak Point Analysis</p>
        </div>
        
        <div class="card">
            <h2>🎯 TARGET & DEPLOY</h2>
            <form id="scanForm">
                <div class="form-group">
                    <label for="targetUrl">TARGET URL</label>
                    <input type="url" id="targetUrl" placeholder="https://target.com" required>
                </div>
                <div class="button-group">
                    <button type="submit" id="scanBtn">▶ INITIATE SCAN</button>
                    <button type="button" id="stopBtn" disabled>⏹ TERMINATE</button>
                </div>
            </form>
            
            <div id="statusBox" class="status">
                <div style="display: flex; align-items: center; gap: 10px;">
                    <span class="loading"></span>
                    <span id="statusText">Scanning...</span>
                </div>
                <div class="progress">
                    <div class="progress-bar" id="progressBar"></div>
                </div>
            </div>
        </div>
        
        <div id="resultsBox" class="card results">
            <h2>📊 EXPLOITATION ANALYSIS</h2>
            
            <div class="stats-grid">
                <div class="stat-box">
                    <div class="label">Total Vulnerabilities</div>
                    <div class="value" id="totalVulns">0</div>
                </div>
                <div class="stat-box">
                    <div class="label">CRITICAL</div>
                    <div class="value" id="criticalCount">0</div>
                </div>
                <div class="stat-box">
                    <div class="label">HIGH RISK</div>
                    <div class="value" id="highCount">0</div>
                </div>
                <div class="stat-box">
                    <div class="label">Exploitable</div>
                    <div class="value" id="exploitableCount">0</div>
                </div>
                <div class="stat-box">
                    <div class="label">CVSS Score</div>
                    <div class="value" id="avgCvss">0.0</div>
                </div>
            </div>
            
            <div class="tabs">
                <button class="tab-btn active" data-tab="critical">🔴 CRITICAL EXPLOITS</button>
                <button class="tab-btn" data-tab="all">📋 ALL FINDINGS</button>
                <button class="tab-btn" data-tab="payloads">🎯 PAYLOADS</button>
            </div>
            
            <div id="critical" class="tab-content active"></div>
            <div id="all" class="tab-content"></div>
            <div id="payloads" class="tab-content"></div>
            
            <div class="button-group" style="margin-top: 20px;">
                <button onclick="exportReport()">💾 EXPORT REPORT</button>
                <button onclick="newScan()">🔄 NEW SCAN</button>
            </div>
        </div>
        
        <div class="footer">
            ⚠️ USE ONLY ON AUTHORIZED SYSTEMS | RESPONSIBLE DISCLOSURE REQUIRED
        </div>
    </div>
    
    <script>
        const API = '/api';
        let currentScanId = null;
        let scanCheckInterval = null;
        
        document.getElementById('scanForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const target = document.getElementById('targetUrl').value;
            
            if (!target) return;
            
            // Reset UI
            document.getElementById('resultsBox').classList.remove('show');
            
            // Show status
            const statusBox = document.getElementById('statusBox');
            statusBox.classList.add('active');
            
            try {
                const response = await fetch(`${API}/scan/start`, {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({target})
                });
                
                const data = await response.json();
                currentScanId = data.scan_id;
                
                // Check status every 2 seconds
                checkScanProgress();
                scanCheckInterval = setInterval(checkScanProgress, 2000);
                
            } catch (err) {
                showAlert('ERROR: ' + err.message, 'error');
            }
        });
        
        async function checkScanProgress() {
            try {
                const response = await fetch(`${API}/scan/status/${currentScanId}`);
                const status = await response.json();
                
                document.getElementById('statusText').textContent = 
                    `Status: ${status.status.toUpperCase()}`;
                document.getElementById('progressBar').style.width = status.progress + '%';
                
                if (status.status === 'complete') {
                    clearInterval(scanCheckInterval);
                    loadResults();
                } else if (status.status === 'error') {
                    clearInterval(scanCheckInterval);
                    showAlert('SCAN ERROR: ' + status.error, 'error');
                }
            } catch (err) {
                console.error(err);
            }
        }
        
        async function loadResults() {
            try {
                const response = await fetch(`${API}/scan/results/${currentScanId}`);
                if (!response.ok) return;
                
                const report = await response.json();
                displayResults(report);
            } catch (err) {
                console.error(err);
            }
        }
        
        function displayResults(report) {
            // Update stats
            document.getElementById('totalVulns').textContent = report.total_vulnerabilities;
            document.getElementById('criticalCount').textContent = report.critical;
            document.getElementById('highCount').textContent = report.high;
            document.getElementById('exploitableCount').textContent = report.exploitable;
            document.getElementById('avgCvss').textContent = report.avg_cvss.toFixed(1);
            
            // Display critical findings
            const criticalHtml = report.high_priority.map(v => 
                `<div class="vulnerability-item severity-${v.severity.toLowerCase()}">
                    <h4>🔴 ${v.name} (CVSS ${v.cvss})</h4>
                    <p><strong>Type:</strong> ${v.category}</p>
                    <p><strong>Exploitation:</strong> ${v.exploitation}</p>
                    <p><strong>Payload:</strong> <div class="payload">${escapeHtml(v.payload_used)}</div></p>
                    <p><strong>Evidence:</strong> ${v.evidence}</p>
                    <p><strong>Target:</strong> ${v.url}</p>
                </div>`
            ).join('');
            document.getElementById('critical').innerHTML = criticalHtml || '<p>No critical vulnerabilities found</p>';
            
            // Display all findings
            const allHtml = report.findings.map(v => 
                `<div class="vulnerability-item severity-${v.severity.toLowerCase()}">
                    <h4>${v.name} (CVSS ${v.cvss})</h4>
                    <p><strong>Severity:</strong> ${v.severity}</p>
                    <p><strong>Exploitation:</strong> ${v.exploitation}</p>
                    <p><strong>Evidence:</strong> ${v.evidence}</p>
                </div>`
            ).join('');
            document.getElementById('all').innerHTML = allHtml || '<p>No vulnerabilities found</p>';
            
            // Display payloads
            const payloadsHtml = report.findings
                .filter(v => v.payload_used)
                .map(v => 
                    `<div class="vulnerability-item">
                        <h4>${v.name}</h4>
                        <p><strong>Payload:</strong></p>
                        <div class="payload">${escapeHtml(v.payload_used)}</div>
                        <p><strong>Target URL:</strong> ${v.url}</p>
                    </div>`
                ).join('');
            document.getElementById('payloads').innerHTML = payloadsHtml || '<p>No payloads used</p>';
            
            // Show results
            document.getElementById('statusBox').classList.remove('active');
            document.getElementById('resultsBox').classList.add('show');
            
            // Setup tabs
            document.querySelectorAll('.tab-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    switchTab(btn.dataset.tab);
                });
            });
        }
        
        function switchTab(tabName) {
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            
            event.target.classList.add('active');
            document.getElementById(tabName).classList.add('active');
        }
        
        function showAlert(msg, type) {
            const alert = document.createElement('div');
            alert.className = `alert alert-${type}`;
            alert.textContent = msg;
            document.querySelector('.container').insertBefore(alert, document.querySelector('.card'));
            setTimeout(() => alert.remove(), 5000);
        }
        
        function exportReport() {
            window.location.href = `/api/export/${currentScanId}`;
        }
        
        function newScan() {
            location.reload();
        }
        
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
    </script>
</body>
</html>
'''

if __name__ == '__main__':
    print("[+] AGGRESSIVE Vulnerability Scanner Web Interface")
    print("[+] Open: http://localhost:5000")
    app.run(debug=False, host='0.0.0.0', port=5000)
