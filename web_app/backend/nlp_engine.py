import re
from typing import Dict, List, Tuple
from enhanced_responses import (
    PASSWORD_RESPONSE, 
    DOWNLOADS_RESPONSE, 
    SOCIAL_ENGINEERING_RESPONSE,
    TWOFACTOR_AUTH_RESPONSE,
    MALWARE_TYPES_RESPONSE
)

class SimpleNLPEngine:
    """Simulated NLP engine with rule-based intent matching for cybersecurity topics"""
    
    def __init__(self):
        self.intent_patterns = {
            "greet": [
                r"\b(hi|hello|hey|good morning|good afternoon|good evening|greetings)\b",
            ],
            "ask_phishing": [
                r"\b(phishing|phish|suspicious email|fake email|scam email|email scam)\b",
                r"\b(identify phishing|recognize phishing|spot phishing|detect phishing)\b",
                r"\b(spear phishing|whaling|clone phishing)\b",
                r"\b(email attack|fraudulent email|fake sender)\b",
            ],
            "ask_phishing_examples": [
                r"\b(phishing example|show.*phishing|phishing.*look like)\b",
                r"\b(real.*phishing|actual.*phishing)\b",
            ],
            "ask_password": [
                r"\b(password|passwords|passphrase|credentials|pass phrase)\b",
                r"\b(strong password|secure password|password security|password strength)\b",
                r"\b(password manager|password vault)\b",
                r"\b(two.?factor|2fa|mfa|multi.?factor)\b",
            ],
            "ask_password_manager": [
                r"\b(password manager|password vault|lastpass|1password|bitwarden)\b",
                r"\b(store.*password|save.*password|manage.*password)\b",
            ],
            "ask_2fa": [
                r"\b(two.?factor|2fa|mfa|multi.?factor|authenticator)\b",
                r"\b(google authenticator|authentication app|yubikey|security key)\b",
            ],
            "ask_malware": [
                r"\b(malware|virus|worm|trojan|spyware|adware)\b",
                r"\b(malicious software|computer virus|infection|infected)\b",
                r"\b(rootkit|keylogger|botnet|cryptojacker)\b",
            ],
            "ask_downloads": [
                r"\b(download|downloads|downloading|file download)\b",
                r"\b(safe download|malware|virus|infected file|trojan)\b",
                r"\b(software download|download software)\b",
            ],
            "ask_social_engineering": [
                r"\b(social engineering|manipulation|pretexting|baiting)\b",
                r"\b(phone scam|caller|impersonat|vishing)\b",
                r"\b(tailgating|shoulder surfing|piggybacking)\b",
                r"\b(quid pro quo|tech support scam)\b",
            ],
            "ask_ransomware": [
                r"\b(ransomware|ransom|crypto.?locker|wannacry)\b",
                r"\b(encrypted.*file|lock.*file)\b",
            ],
            "ask_vpn": [
                r"\b(vpn|virtual private network|secure connection)\b",
                r"\b(public wifi|wifi security)\b",
            ],
            "start_quiz": [
                r"\b(quiz|test|exam|assessment|evaluate|challenge)\b",
                r"\b(start quiz|take quiz|do quiz|begin quiz)\b",
            ],
            "ask_help": [
                r"\b(help|assist|guide|what can you do|how does this work|commands)\b",
            ],
            "goodbye": [
                r"\b(bye|goodbye|see you|exit|quit|thanks|thank you)\b",
            ],
        }
        
        self.responses = {
            "greet": [
                "Welcome to CyberWise! 👋 I'm your cybersecurity awareness companion. I can help you learn about phishing, password security, safe downloads, and social engineering. What would you like to explore?",
                "Hello! Ready to boost your cybersecurity knowledge? I can teach you about various security topics or test your skills with quizzes. How can I help you today?",
            ],
            "ask_phishing": [
                """🎣 **Phishing Awareness - Complete Guide**

**What is Phishing?**
Phishing is a cyber attack where criminals impersonate trusted organizations to steal sensitive information like passwords, credit card numbers, or personal data through deceptive emails, messages, or websites.

**Types of Phishing:**
• **Email Phishing** - Mass emails pretending to be from banks, companies, or government
• **Spear Phishing** - Targeted attacks on specific individuals using personalized information
• **Whaling** - Attacks targeting high-profile executives (CEOs, CFOs)
• **Clone Phishing** - Copying legitimate emails and replacing links with malicious ones
• **Vishing** - Phone-based phishing (voice phishing)
• **Smishing** - SMS/text message phishing

**Red Flags to Watch For:**
✗ Suspicious sender email (check domain carefully!)
✗ Urgent language ("Act now!", "Account suspended!")
✗ Generic greetings ("Dear Customer" instead of your name)
✗ Spelling and grammar errors
✗ Requests for personal/financial information
✗ Suspicious links (hover to preview URL)
✗ Unexpected attachments
✗ Too-good-to-be-true offers
✗ Mismatched URLs (paypa1.com vs paypal.com)

**How to Verify Suspicious Emails:**
1. **Check sender domain** - Look at email address after @ symbol
2. **Hover over links** - See actual URL before clicking
3. **Contact directly** - Use phone number from official website
4. **Look for HTTPS** - But remember, phishing sites can have it too
5. **Verify with sender** - Through separate communication channel

**Real-World Example:**
❌ BAD: "Your Amazon account has been locked! Click here immediately: http://amazon-security-check.xyz"
✓ GOOD: Log into Amazon directly through browser, not email link

**If You Suspect Phishing:**
1. Don't click links or download attachments
2. Don't reply to the email
3. Forward to your IT/security team
4. Report to anti-phishing organizations
5. Delete the email
6. If you clicked a link: change passwords, scan for malware, monitor accounts

**Pro Tip:** Legitimate companies NEVER ask for passwords, credit cards, or SSN via email!

Want to test your phishing detection skills? Type 'start quiz' to try the Phishing Awareness Quiz! 📝""",
            ],
            "ask_phishing_examples": [
                """🚨 **Real Phishing Examples & How to Spot Them**

**Example 1: Fake Banking Email**
```
From: security@chase-bank-verify.com ❌
Subject: URGENT: Unusual Activity Detected
"Dear Customer, We detected suspicious login attempts. 
Click here to verify: http://chase-secure.tk/verify"
```
**Red Flags:** Generic greeting, suspicious domain (.tk), urgency, unofficial email domain

**Example 2: Spear Phishing (Targeted)**
```
From: ceo@company.com ✓ (but spoofed!)
Subject: Urgent Wire Transfer Needed
"Hi Sarah, I'm in a meeting and need you to wire $50,000 
to this vendor immediately. Details attached."
```
**Red Flags:** Urgency, unusual request, pressure to act without verification

**Example 3: Prize/Lottery Scam**
```
From: notificationcenter@gmail.com ❌
Subject: You've won $1,000,000!
"Congratulations! Your email won our international lottery. 
Send your bank details to claim your prize."
```
**Red Flags:** Unsolicited prize, you never entered, requests bank info

**Example 4: Clone Phishing**
```
Looks identical to Netflix email you received before,
but with subtle domain change:
Real: @netflix.com
Fake: @netflixsupport.com ❌
```
**Red Flags:** Resend of old email, domain variation, asks to "re-verify" payment

**How Attackers Make Emails Look Real:**
• Copy official logos and branding
• Use similar domain names (amaz0n.com, app1e.com)
• Spoof sender addresses (shows real name but fake email)
• Create urgency to bypass critical thinking
• Include personal details from data breaches

**Always Remember:** When in doubt, go directly to the website or call the company using official contact information!""",
            ],
            "ask_password": [
                PASSWORD_RESPONSE,
            ],
            "ask_password_manager": [
                """🔑 **Password Managers - Your Security Best Friend**

A password manager is software that securely stores and manages all your passwords in an encrypted vault, protected by one master password.

**Top Password Managers (2024):**

**1. 1Password** - $2.99/month
   ✓ Best overall
   ✓ Travel mode
   ✓ Family sharing
   ✓ Excellent security
   
**2. Bitwarden** - Free / $10/year
   ✓ Open source
   ✓ Best free option
   ✓ Self-hosting option
   ✓ Audit verified

**3. LastPass** - Free / $3/month
   ✓ User-friendly
   ✓ Auto-fill
   ✓ Emergency access
   
**4. Dashlane** - $4.99/month
   ✓ Dark web monitoring
   ✓ VPN included
   ✓ Beautiful interface

**How They Work:**
1. Create ONE strong master password
2. Manager generates secure passwords for each site
3. Auto-fills credentials when needed
4. Syncs across all devices
5. Alerts you to breaches

**Why You Need One:**
• Average person has 100+ accounts
• Impossible to remember unique passwords
• Prevents password reuse
• Generates unbreakable passwords
• Saves time typing
• Identifies weak/reused passwords
• Monitors data breaches

Want to learn more about password security? Ask me about 'password best practices'!""",
            ],
            "ask_2fa": [
                TWOFACTOR_AUTH_RESPONSE,
            ],
            "ask_malware": [
                MALWARE_TYPES_RESPONSE,
            ],
            "ask_downloads": [
                DOWNLOADS_RESPONSE,
            ],
            "ask_ransomware": [
                """🚨 **Ransomware - The Digital Hostage Situation**

**What is Ransomware?**
Malware that encrypts your files and demands payment (usually cryptocurrency) to decrypt them. It's one of the fastest-growing cyber threats.

**How It Spreads:**
• Phishing emails with malicious attachments
• Infected downloads from untrusted sites
• Compromised websites (drive-by downloads)
• Exploit kits targeting vulnerabilities
• Remote Desktop Protocol (RDP) attacks

**Famous Ransomware Attacks:**
• **WannaCry** (2017) - Affected 200,000+ victims in 150 countries
• **NotPetya** (2017) - $10 billion in damages
• **Colonial Pipeline** (2021) - Fuel shortage across US East Coast

**Prevention is Key:**
✓ **Backup, backup, backup!** (3-2-1 rule)
  - 3 copies of data
  - 2 different storage types
  - 1 off-site backup
✓ Keep software updated (patches vulnerabilities)
✓ Use antivirus with ransomware protection
✓ Don't open suspicious emails/attachments
✓ Disable macros in Office documents
✓ Use ad blockers
✓ Segment networks
✓ Limit user permissions
✓ Enable "Show file extensions"
✓ Disable Remote Desktop if not needed

**If You're Infected:**
1. **Disconnect** from network immediately
2. **Don't pay** the ransom (no guarantee of recovery)
3. **Report** to law enforcement (FBI IC3)
4. **Restore** from backups
5. **Scan** and remove malware
6. **Change** all passwords
7. **Learn** from the incident

**The 3-2-1 Backup Rule Explained:**
• 3 total copies of your data
• 2 local backups on different devices
• 1 off-site backup (cloud or physical location)

Remember: Backups are your best defense against ransomware!""",
            ],
            "ask_vpn": [
                """🌐 **VPN & Wi-Fi Security**

**What is a VPN?**
A Virtual Private Network creates an encrypted tunnel between your device and a VPN server, hiding your internet activity and protecting data from interception.

**When to Use a VPN:**
✓ **Public Wi-Fi** (coffee shops, airports, hotels)
✓ **Traveling** (especially international)
✓ **Accessing sensitive data** remotely
✓ **Privacy** from ISP tracking
✓ **Bypassing geo-restrictions**

**Public Wi-Fi Dangers:**
❌ Man-in-the-middle attacks
❌ Packet sniffing
❌ Evil twin networks
❌ Session hijacking
❌ Malware distribution

**Public Wi-Fi Safety Rules:**

**1. Verify Network Name**
• Ask staff for official network name
• Beware of similar names ("Starbucks_WiFi" vs "Starbucks_Free")
• Avoid networks without passwords

**2. Use VPN Always**
• Encrypts all traffic
• Protects from snooping
• Use paid, trusted VPNs

**3. HTTPS Only**
• Check for lock icon
• Never enter passwords on HTTP
• Use HTTPS Everywhere extension

**4. Disable Sharing**
• Turn off file sharing
• Disable AirDrop
• Set network to "Public"

**5. Two-Factor Authentication**
• Additional protection if password stolen
• SMS vulnerable on public Wi-Fi
• Use app-based 2FA

**6. Avoid Sensitive Transactions**
• No banking on public Wi-Fi
• No sensitive work
• Wait for secure connection

**Trusted VPN Providers:**
• NordVPN
• ExpressVPN  
• ProtonVPN
• Surfshark
• Mullvad

**Free VPNs - Beware!**
❌ May sell your data
❌ Slower speeds
❌ Limited security
❌ Logging policies

**Remember:** VPN is essential for public Wi-Fi. Your data is valuable - protect it!""",
            ],
            "ask_social_engineering": [
                SOCIAL_ENGINEERING_RESPONSE,
            ],
            "ask_help": [
                "I'm here to help you learn about cybersecurity! 🛡️\n\n**Topics I can teach you about:**\n• Phishing awareness\n• Password security\n• Safe download practices\n• Social engineering defense\n\n**Interactive features:**\n• Take quizzes to test your knowledge\n• Get scenario-based learning\n• Track your progress\n\nJust ask me about any topic, or say 'start quiz' to test your skills!",
            ],
            "goodbye": [
                "Stay safe online! 🛡️ Remember what you've learned and apply it daily. Feel free to come back anytime to refresh your knowledge!",
                "Thank you for improving your cybersecurity awareness! Keep practicing these skills. Goodbye and stay secure! 🔒",
            ],
        }
    
    def predict_intent(self, text: str) -> Tuple[str, float]:
        """Predict intent from user message"""
        text_lower = text.lower()
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    confidence = 0.85 + (len(re.findall(pattern, text_lower)) * 0.05)
                    return intent, min(confidence, 0.99)
        
        return "unknown", 0.3
    
    def generate_response(self, intent: str) -> str:
        """Generate response based on intent"""
        if intent in self.responses:
            import random
            return random.choice(self.responses[intent])
        else:
            return "I'm not sure I understood that. Could you ask about phishing, passwords, safe downloads, or social engineering? You can also say 'start quiz' to test your knowledge!"

nlp_engine = SimpleNLPEngine()
