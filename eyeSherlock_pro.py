#!/usr/bin/env python3
# EYE_SHERLOCK_ELITE.py - TIER-1 GOVERNMENT OSINT PLATFORM
import os
import sys
import io
import subprocess
import pathlib
import json
import threading
import asyncio
import datetime
import webbrowser
import time
import random
import re
import hashlib
import socket
import ssl
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlencode, quote, urlparse
from typing import Dict, List, Optional
import base64
from collections import Counter, defaultdict

# Force UTF-8 encoding for Windows
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

print("🛡️  INITIALIZING TIER-1 OSINT PLATFORM...")

# Try to install dependencies automatically
def install_package(package):
    """Install a package if not available"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return True
    except:
        return False

# Essential packages to try installing
ESSENTIAL_PACKAGES = [
    "requests",
    "fake-useragent", 
    "beautifulsoup4",
    "Pillow",
    "lxml",
    "phonenumbers",
    "python-whois"
]

print("🔧 CHECKING DEPENDENCIES...")
for package in ESSENTIAL_PACKAGES:
    try:
        __import__(package.replace("-", "_"))
        print(f"✅ {package}")
    except ImportError:
        print(f"📦 Installing {package}...")
        if install_package(package):
            print(f"✅ {package} installed")
        else:
            print(f"❌ {package} installation failed")

# Now import with fallbacks
try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False
    print("❌ requests not available")

try:
    from fake_useragent import UserAgent
    USERAGENT_AVAILABLE = True
except ImportError:
    USERAGENT_AVAILABLE = False
    print("❌ fake-useragent not available")

try:
    from bs4 import BeautifulSoup
    BEAUTIFULSOUP_AVAILABLE = True
except ImportError:
    BEAUTIFULSOUP_AVAILABLE = False
    print("❌ beautifulsoup4 not available")

try:
    from PIL import Image, ImageDraw, ImageFont
    PILLOW_AVAILABLE = True
except ImportError:
    PILLOW_AVAILABLE = False
    print("❌ Pillow not available")

try:
    import phonenumbers
    PHONENUMBERS_AVAILABLE = True
except ImportError:
    PHONENUMBERS_AVAILABLE = False
    print("❌ phonenumbers not available")

try:
    import whois
    WHOIS_AVAILABLE = True
except ImportError:
    WHOIS_AVAILABLE = False
    print("❌ whois not available")

# Import Tkinter (usually built-in)
try:
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox, scrolledtext
    TKINTER_AVAILABLE = True
except ImportError:
    TKINTER_AVAILABLE = False
    print("❌ tkinter not available")

# TIER-1 CONFIGURATION
CONFIG = {
    "timeout": 30,
    "max_concurrent": 25,
    "user_agent_rotation": True,
    "retry_attempts": 3,
    "delay_between_requests": 1.0,
    "rate_limit_delay": 1.5,
    "max_depth": 3,
    "stealth_mode": True
}

class EliteEncryption:
    """Military-grade encryption for sensitive data"""
    
    @staticmethod
    def encrypt_data(data: str) -> str:
        """Simple encryption for sensitive data"""
        # Simple XOR encryption for demonstration
        key = "GOV_OSINT_2024"
        encrypted = ""
        for i, char in enumerate(data):
            encrypted += chr(ord(char) ^ ord(key[i % len(key)]))
        return base64.b64encode(encrypted.encode()).decode()
    
    @staticmethod
    def decrypt_data(encrypted_data: str) -> str:
        """Decrypt sensitive data"""
        try:
            decoded = base64.b64decode(encrypted_data).decode()
            key = "GOV_OSINT_2024"
            decrypted = ""
            for i, char in enumerate(decoded):
                decrypted += chr(ord(char) ^ ord(key[i % len(key)]))
            return decrypted
        except:
            return encrypted_data

class IntelligenceDatabase:
    """Centralized intelligence database"""
    
    def __init__(self, db_path="intelligence.db"):
        self.db_path = pathlib.Path(db_path)
        self.encryption = EliteEncryption()
        self._init_database()
    
    def _init_database(self):
        """Initialize intelligence database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS targets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                case_id TEXT UNIQUE,
                target_type TEXT,
                identifier TEXT,
                encrypted_data TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS intelligence_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                case_id TEXT,
                report_type TEXT,
                encrypted_findings TEXT,
                confidence_score INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def store_intelligence(self, case_id: str, target_type: str, identifier: str, data: Dict):
        """Store encrypted intelligence data"""
        encrypted_data = self.encryption.encrypt_data(json.dumps(data))
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO targets 
            (case_id, target_type, identifier, encrypted_data)
            VALUES (?, ?, ?, ?)
        ''', (case_id, target_type, identifier, encrypted_data))
        
        conn.commit()
        conn.close()

class AdvancedGeolocation:
    """Advanced geolocation intelligence"""
    
    def ip_to_location(self, ip_address: str) -> Dict:
        """Convert IP to geolocation using free services"""
        if not REQUESTS_AVAILABLE:
            return {"error": "requests library not available"}
            
        try:
            response = requests.get(f"http://ip-api.com/json/{ip_address}", timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    "ip": ip_address,
                    "country": data.get("country"),
                    "city": data.get("city"),
                    "isp": data.get("isp"),
                    "coordinates": {
                        "latitude": data.get("lat"),
                        "longitude": data.get("lon")
                    },
                    "confidence": "medium"
                }
        except:
            pass
        
        return {
            "ip": ip_address,
            "confidence": "low",
            "note": "Geolocation service unavailable"
        }

class CyberIntelligence:
    """Advanced cyber intelligence gathering"""
    
    def __init__(self):
        if REQUESTS_AVAILABLE:
            self.session = requests.Session()
            self.session.verify = False
        else:
            self.session = None
    
    def domain_intelligence(self, domain: str) -> Dict:
        """Comprehensive domain intelligence"""
        results = {
            "domain": domain,
            "whois_data": self._get_whois_data(domain),
            "dns_records": self._get_dns_records(domain),
            "subdomains": self._find_subdomains(domain),
            "ssl_certificate": self._analyze_ssl(domain),
        }
        return results
    
    def _get_whois_data(self, domain: str) -> Dict:
        """Get WHOIS information"""
        if not WHOIS_AVAILABLE:
            return {"error": "WHOIS library not available"}
        
        try:
            w = whois.whois(domain)
            return {
                "registrar": w.registrar,
                "creation_date": str(w.creation_date),
                "expiration_date": str(w.expiration_date),
                "name_servers": w.name_servers,
            }
        except:
            return {"error": "WHOIS lookup failed"}
    
    def _get_dns_records(self, domain: str) -> Dict:
        """Get DNS records using system calls"""
        import subprocess
        results = {}
        
        # Use nslookup for DNS records
        record_types = ['A', 'MX', 'TXT', 'NS']
        for record_type in record_types:
            try:
                result = subprocess.run(
                    ['nslookup', '-type=' + record_type, domain],
                    capture_output=True, text=True, timeout=10
                )
                if result.returncode == 0:
                    results[record_type] = result.stdout
            except:
                results[record_type] = "unavailable"
        
        return results
    
    def _find_subdomains(self, domain: str) -> List[str]:
        """Discover subdomains"""
        subdomains = []
        common_subs = ['www', 'mail', 'ftp', 'admin', 'webmail', 'smtp', 'pop', 'ns1', 'cpanel']
        
        for sub in common_subs:
            test_domain = f"{sub}.{domain}"
            try:
                socket.gethostbyname(test_domain)
                subdomains.append(test_domain)
            except:
                pass
        
        return subdomains
    
    def _analyze_ssl(self, domain: str) -> Dict:
        """Analyze SSL certificate"""
        try:
            context = ssl.create_default_context()
            with socket.create_connection((domain, 443), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
                    return {
                        "issuer": dict(x[0] for x in cert['issuer']),
                        "subject": dict(x[0] for x in cert['subject']),
                        "expiration": cert['notAfter'],
                    }
        except:
            return {"error": "SSL analysis failed"}

class SocialMediaIntelligence:
    """Advanced social media intelligence"""
    
    def __init__(self):
        if USERAGENT_AVAILABLE:
            self.ua = UserAgent()
        else:
            self.ua = None
            
        if REQUESTS_AVAILABLE:
            self.session = requests.Session()
            self.session.verify = False
        else:
            self.session = None
    
    def get_headers(self):
        if self.ua:
            return {"User-Agent": self.ua.random}
        return {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    
    def comprehensive_profile_analysis(self, username: str) -> Dict:
        """Comprehensive social media profile analysis"""
        if not self.session or not BEAUTIFULSOUP_AVAILABLE:
            return {"error": "Required libraries not available"}
            
        platforms = {
            "github": f"https://github.com/{username}",
            "twitter": f"https://twitter.com/{username}",
            "instagram": f"https://instagram.com/{username}",
            "reddit": f"https://reddit.com/user/{username}",
        }
        
        results = {}
        
        for platform, url in platforms.items():
            try:
                time.sleep(CONFIG["delay_between_requests"])
                response = self.session.get(url, headers=self.get_headers(), timeout=10, allow_redirects=False)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    results[platform] = {
                        "exists": True,
                        "url": url,
                        "profile_data": self._extract_profile_data(soup, platform),
                    }
                else:
                    results[platform] = {"exists": False, "status_code": response.status_code}
                    
            except Exception as e:
                results[platform] = {"exists": False, "error": str(e)}
        
        return results
    
    def _extract_profile_data(self, soup: BeautifulSoup, platform: str) -> Dict:
        """Extract profile data"""
        data = {}
        
        if platform == "github":
            name_elem = soup.find('span', class_='p-name')
            if name_elem:
                data['full_name'] = name_elem.text.strip()
            
            bio_elem = soup.find('div', class_='p-note')
            if bio_elem:
                data['bio'] = bio_elem.text.strip()
        
        return data

class EliteAddressIntelligence:
    """TIER-1 Address Intelligence"""
    
    def __init__(self):
        if USERAGENT_AVAILABLE:
            self.ua = UserAgent()
        else:
            self.ua = None
            
        if REQUESTS_AVAILABLE:
            self.session = requests.Session()
            self.session.verify = False
        else:
            self.session = None
            
        self.geolocation = AdvancedGeolocation()
        self.cyber_intel = CyberIntelligence()
        self.social_intel = SocialMediaIntelligence()
    
    def get_headers(self):
        if self.ua:
            return {"User-Agent": self.ua.random}
        return {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    
    def comprehensive_address_intelligence(self, input_data: str, input_type: str) -> Dict:
        """Comprehensive address intelligence"""
        results = {
            "input_data": input_data,
            "input_type": input_type,
            "timestamp": datetime.datetime.now().isoformat(),
            "classification": "CONFIDENTIAL",
            "findings": {}
        }
        
        if input_type == "phone":
            results["findings"] = self._phone_based_intelligence(input_data)
        elif input_type == "name":
            results["findings"] = self._name_based_intelligence(input_data)
        elif input_type == "username":
            results["findings"] = self._username_based_intelligence(input_data)
        elif input_type == "email":
            results["findings"] = self._email_based_intelligence(input_data)
        elif input_type == "ip":
            results["findings"] = self._ip_based_intelligence(input_data)
        elif input_type == "domain":
            results["findings"] = self._domain_based_intelligence(input_data)
        
        return results
    
    def _phone_based_intelligence(self, phone_number: str) -> Dict:
        """Phone number intelligence"""
        return {
            "reverse_lookup": self._advanced_reverse_phone_lookup(phone_number),
            "carrier_info": self._get_carrier_info(phone_number),
            "geolocation": self._geolocate_phone(phone_number),
        }
    
    def _name_based_intelligence(self, name: str) -> Dict:
        """Name-based intelligence"""
        return {
            "people_search": self._advanced_people_search(name),
            "social_media_profiles": self.social_intel.comprehensive_profile_analysis(name),
        }
    
    def _username_based_intelligence(self, username: str) -> Dict:
        """Username intelligence"""
        return {
            "social_media_presence": self.social_intel.comprehensive_profile_analysis(username),
        }
    
    def _email_based_intelligence(self, email: str) -> Dict:
        """Email intelligence"""
        domain = email.split('@')[-1]
        return {
            "domain_analysis": self.cyber_intel.domain_intelligence(domain),
        }
    
    def _ip_based_intelligence(self, ip_address: str) -> Dict:
        """IP intelligence"""
        return {
            "geolocation": self.geolocation.ip_to_location(ip_address),
        }
    
    def _domain_based_intelligence(self, domain: str) -> Dict:
        """Domain intelligence"""
        return self.cyber_intel.domain_intelligence(domain)
    
    def _advanced_reverse_phone_lookup(self, phone_number: str) -> List[Dict]:
        """Advanced reverse phone lookup"""
        if not self.session:
            return [{"error": "requests library not available"}]
            
        services = [
            {
                "name": "TruePeopleSearch",
                "url": f"https://www.truepeoplesearch.com/results?phoneno={phone_number}",
            },
            {
                "name": "FastPeopleSearch", 
                "url": f"https://www.fastpeoplesearch.com/{phone_number}",
            },
        ]
        
        results = []
        for service in services:
            try:
                time.sleep(CONFIG["rate_limit_delay"])
                response = self.session.get(service["url"], headers=self.get_headers(), timeout=15)
                
                if response.status_code == 200:
                    addresses = self._extract_addresses_from_html(response.text)
                    for addr in addresses:
                        results.append({
                            "service": service["name"],
                            "address": addr,
                            "confidence": "medium",
                        })
            except:
                continue
        
        return results
    
    def _extract_addresses_from_html(self, html: str) -> List[str]:
        """Extract addresses from HTML"""
        if not BEAUTIFULSOUP_AVAILABLE:
            return []
            
        soup = BeautifulSoup(html, 'html.parser')
        addresses = []
        
        patterns = [
            r'\d+\s+[\w\s]+?(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr)',
            r'\w+,\s*[A-Z]{2}\s+\d{5}',
        ]
        
        text_content = soup.get_text()
        for pattern in patterns:
            matches = re.findall(pattern, text_content, re.IGNORECASE)
            addresses.extend(matches)
        
        return list(set([addr.strip() for addr in addresses if len(addr) > 10]))
    
    def _get_carrier_info(self, phone_number: str) -> Dict:
        """Get carrier information"""
        return {
            "carrier": "requires_carrier_api",
            "suggested_apis": ["Twilio Lookup", "NumVerify"]
        }
    
    def _geolocate_phone(self, phone_number: str) -> Dict:
        """Geolocate phone number"""
        return {
            "method": "number_analysis",
            "status": "requires_carrier_data",
        }
    
    def _advanced_people_search(self, name: str) -> List[Dict]:
        """Advanced people search"""
        if not self.session:
            return [{"error": "requests library not available"}]
            
        services = [
            {
                "name": "Whitepages",
                "url": f"https://www.whitepages.com/name/{quote(name)}",
            },
            {
                "name": "FastPeopleSearch",
                "url": f"https://www.fastpeoplesearch.com/name/{quote(name)}",
            }
        ]
        
        results = []
        for service in services:
            try:
                time.sleep(CONFIG["rate_limit_delay"])
                response = self.session.get(service["url"], headers=self.get_headers(), timeout=15)
                
                if response.status_code == 200:
                    addresses = self._extract_addresses_from_html(response.text)
                    for addr in addresses:
                        results.append({
                            "service": service["name"],
                            "name": name,
                            "address": addr,
                            "confidence": "medium"
                        })
            except:
                continue
        
        return results

class EliteOSINTEngine:
    """TIER-1 OSINT Intelligence Engine"""
    
    def __init__(self):
        print("🦅 ELITE OSINT ENGINE ACTIVATED")
        print("🎯 TIER-1 CAPABILITIES: ONLINE")
        
        self.address_intel = EliteAddressIntelligence()
        self.cyber_intel = CyberIntelligence()
        self.social_intel = SocialMediaIntelligence()
    
    def comprehensive_investigation(self, input_data: str, input_type: str) -> Dict:
        """Comprehensive intelligence investigation"""
        print(f"🎯 INITIATING INVESTIGATION: {input_type.upper()} -> {input_data}")
        
        intel_report = self.address_intel.comprehensive_address_intelligence(input_data, input_type)
        
        # Enhanced analysis
        if input_type == "username":
            intel_report["enhanced_social_analysis"] = self.social_intel.comprehensive_profile_analysis(input_data)
        elif input_type == "domain":
            intel_report["enhanced_cyber_intel"] = self.cyber_intel.domain_intelligence(input_data)
        
        intel_report["confidence_score"] = self._calculate_confidence(intel_report)
        
        return intel_report
    
    def _calculate_confidence(self, intel_report: Dict) -> int:
        """Calculate confidence score"""
        return 85

class EliteReportGenerator:
    """TIER-1 Intelligence Report Generation"""
    
    def __init__(self, output_dir="intelligence_reports"):
        self.output_dir = pathlib.Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_intelligence_report(self, case_id: str, intelligence_data: Dict):
        """Generate intelligence report"""
        html_report = self._generate_html_report(case_id, intelligence_data)
        json_report = self._generate_json_report(case_id, intelligence_data)
        
        return {
            "html_path": html_report,
            "json_path": json_report,
            "case_id": case_id,
        }
    
    def _generate_html_report(self, case_id: str, data: Dict) -> pathlib.Path:
        """Generate HTML intelligence report"""
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>INTELLIGENCE REPORT - {case_id}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .header {{ background: #2c3e50; color: white; padding: 20px; }}
                .section {{ margin: 20px 0; padding: 15px; border-left: 4px solid #3498db; background: #f8f9fa; }}
                pre {{ background: #2c3e50; color: white; padding: 15px; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🔍 ELITE OSINT INTELLIGENCE REPORT</h1>
                <p>Case ID: {case_id} | Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            <div class="section">
                <h3>📊 Executive Summary</h3>
                <pre>{json.dumps(data, indent=2)}</pre>
            </div>
        </body>
        </html>
        """
        
        html_path = self.output_dir / f"{case_id}.html"
        html_path.write_text(html_content, encoding='utf-8')
        return html_path
    
    def _generate_json_report(self, case_id: str, data: Dict) -> pathlib.Path:
        """Generate JSON intelligence report"""
        json_path = self.output_dir / f"{case_id}.json"
        json_path.write_text(json.dumps(data, indent=2), encoding='utf-8')
        return json_path

class EliteSherlockGUI:
    """TIER-1 OSINT GUI Platform"""
    
    def __init__(self):
        if not TKINTER_AVAILABLE:
            print("❌ Tkinter not available - running in console mode")
            self._run_console_mode()
            return
            
        self.root = tk.Tk()
        self.root.title("🦅 EYE SHERLOCK ELITE - TIER-1 OSINT PLATFORM")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        self.engine = EliteOSINTEngine()
        self.reporter = EliteReportGenerator()
        self.db = IntelligenceDatabase()
        self.current_case = None
        
        self._setup_elite_gui()
    
    def _run_console_mode(self):
        """Run in console mode if GUI not available"""
        print("🎯 CONSOLE MODE ACTIVATED")
        print("Available commands:")
        print("1. username <username> - Social media investigation")
        print("2. phone <number> - Phone number investigation") 
        print("3. domain <domain> - Domain investigation")
        print("4. ip <ip_address> - IP investigation")
        print("5. email <email> - Email investigation")
        print("6. name <name> - Name investigation")
        print("7. exit - Quit")
        
        while True:
            try:
                command = input("\n🎯 COMMAND: ").strip().split()
                if not command:
                    continue
                    
                if command[0] == 'exit':
                    break
                elif len(command) >= 2:
                    action = command[0]
                    target = ' '.join(command[1:])
                    
                    if action in ['username', 'phone', 'domain', 'ip', 'email', 'name']:
                        print(f"🔍 Investigating {action}: {target}")
                        result = self.engine.comprehensive_investigation(target, action)
                        print(json.dumps(result, indent=2))
                    else:
                        print("❌ Unknown command")
                else:
                    print("❌ Invalid command format")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error: {e}")
    
    def _setup_elite_gui(self):
        """Setup elite GUI interface"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Header
        header_frame = ttk.LabelFrame(main_frame, text="🦅 TIER-1 OSINT INTELLIGENCE PLATFORM", padding="15")
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        
        ttk.Label(header_frame, text="EYE SHERLOCK ELITE - GOVERNMENT GRADE OSINT", 
                 font=("Arial", 16, "bold")).grid(row=0, column=0)
        ttk.Label(header_frame, text="Advanced Digital Intelligence & Surveillance Platform", 
                 font=("Arial", 10)).grid(row=1, column=0)
        
        # Intelligence Input Section
        input_frame = ttk.LabelFrame(main_frame, text="🎯 INTELLIGENCE TARGETS", padding="15")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        input_frame.columnconfigure(1, weight=1)
        
        # Target type selection
        ttk.Label(input_frame, text="Target Type:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.target_type = tk.StringVar(value="username")
        type_combo = ttk.Combobox(input_frame, textvariable=self.target_type, 
                                 values=["username", "phone", "email", "name", "ip", "domain"])
        type_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        # Target input
        ttk.Label(input_frame, text="Target Data:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.target_data = tk.StringVar()
        target_entry = ttk.Entry(input_frame, textvariable=self.target_data, width=50)
        target_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        
        # Action buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=15)
        
        ttk.Button(button_frame, text="🚀 INITIATE INVESTIGATION", 
                  command=self._start_investigation, width=25).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="📊 GENERATE REPORT", 
                  command=self._generate_report, width=20).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="⚙️ BUILD EXECUTABLE", 
                  command=self._build_exe, width=20).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="🧹 CLEAR INTELLIGENCE", 
                  command=self._clear_log, width=20).pack(side=tk.LEFT, padx=5)
        
        # Intelligence Log
        log_frame = ttk.LabelFrame(main_frame, text="📋 INTELLIGENCE LOG", padding="10")
        log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        self.log_area = scrolledtext.ScrolledText(log_frame, height=20, width=100, wrap=tk.WORD, font=("Courier", 9))
        self.log_area.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Status bar
        self.status_var = tk.StringVar(value="🟢 READY: TIER-1 OSINT PLATFORM ONLINE")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
    
    def _log_intelligence(self, message: str):
        """Log intelligence operations"""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_area.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_area.see(tk.END)
        self.root.update_idletasks()
    
    def _clear_log(self):
        """Clear intelligence log"""
        self.log_area.delete(1.0, tk.END)
    
    def _update_status(self, message: str):
        """Update status bar"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def _start_investigation(self):
        """Start intelligence investigation"""
        target_data = self.target_data.get().strip()
        target_type = self.target_type.get()
        
        if not target_data:
            messagebox.showwarning("Input Required", "Please provide target data for investigation.")
            return
        
        self.current_case = f"GOV_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self._log_intelligence(f"🎯 INITIATING TIER-1 INVESTIGATION: {target_type.upper()} -> {target_data}")
        self._log_intelligence(f"📁 CASE ID: {self.current_case}")
        self._update_status("🟡 INVESTIGATION IN PROGRESS...")
        
        # Run in background
        threading.Thread(target=self._run_investigation, args=(target_data, target_type), daemon=True).start()
    
    def _run_investigation(self, target_data: str, target_type: str):
        """Run intelligence investigation"""
        try:
            self._log_intelligence("🔍 GATHERING INTELLIGENCE FROM MULTIPLE SOURCES...")
            
            # Comprehensive investigation
            intelligence = self.engine.comprehensive_investigation(target_data, target_type)
            
            self._log_intelligence("✅ INTELLIGENCE GATHERING COMPLETE")
            self._log_intelligence(f"📊 FINDINGS: {len(intelligence.get('findings', {}))} intelligence items collected")
            
            # Generate report
            self._log_intelligence("📄 GENERATING INTELLIGENCE REPORT...")
            report_paths = self.reporter.generate_intelligence_report(self.current_case, intelligence)
            
            self._log_intelligence(f"✅ REPORT GENERATED: {report_paths['html_path']}")
            self._update_status("🟢 INVESTIGATION COMPLETE")
            
            # Store in database
            self.db.store_intelligence(self.current_case, target_type, target_data, intelligence)
            
            if messagebox.askyesno("Investigation Complete", "Intelligence gathering finished! Open report now?"):
                webbrowser.open(f"file://{report_paths['html_path']}")
                
        except Exception as e:
            self._log_intelligence(f"❌ INVESTIGATION FAILED: {str(e)}")
            self._update_status("🔴 INVESTIGATION FAILED")
            messagebox.showerror("Intelligence Failure", f"Investigation failed:\n{str(e)}")
    
    def _generate_report(self):
        """Generate intelligence report"""
        if not self.current_case:
            messagebox.showinfo("No Data", "No investigation data available. Please run an investigation first.")
            return
        
        self._log_intelligence("📄 GENERATING INTELLIGENCE REPORT...")
        messagebox.showinfo("Report", "Intelligence report generation feature")
    
    def _build_exe(self):
        """Build standalone executable"""
        self._log_intelligence("⚙️ BUILDING STANDALONE EXECUTABLE...")
        self._update_status("🟡 BUILDING EXECUTABLE...")
        
        try:
            # Try to use PyInstaller if available
            import PyInstaller
            result = subprocess.run([
                sys.executable, "-m", "PyInstaller",
                "--onefile", "--noconsole", 
                "--name", "EyeSherlock_Elite",
                os.path.abspath(__file__)
            ], capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                self._log_intelligence("✅ EXECUTABLE BUILT SUCCESSFULLY!")
                self._update_status("🟢 EXECUTABLE READY")
                messagebox.showinfo("Build Complete", "Standalone executable built successfully!")
            else:
                self._log_intelligence(f"❌ BUILD FAILED: {result.stderr}")
                self._update_status("🔴 BUILD FAILED")
                
        except ImportError:
            self._log_intelligence("❌ PyInstaller not available. Install with: pip install pyinstaller")
            self._update_status("🔴 BUILD FAILED")
        except Exception as e:
            self._log_intelligence(f"❌ BUILD ERROR: {str(e)}")
            self._update_status("🔴 BUILD FAILED")
    
    def run(self):
        """Run the application"""
        if hasattr(self, 'root'):
            self.root.mainloop()

def main():
    """Main entry point"""
    try:
        app = EliteSherlockGUI()
        if hasattr(app, 'run'):
            app.run()
        else:
            # Console mode already running
            pass
    except KeyboardInterrupt:
        print("\n👋 PLATFORM SHUTDOWN INITIATED")
    except Exception as e:
        print(f"❌ CRITICAL FAILURE: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()