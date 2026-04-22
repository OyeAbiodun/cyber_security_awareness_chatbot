QUIZ_DATA = {
    "phishing": {
        "title": "Phishing Awareness Quiz",
        "description": "Test your ability to identify and avoid phishing attacks",
        "questions": [
            {
                "id": 1,
                "question": "Which of the following is NOT a common sign of a phishing email?",
                "options": [
                    "Sender's email address looks suspicious or misspelled",
                    "Email contains urgent language demanding immediate action",
                    "Email is properly addressed to you by name with company logo",
                    "Links in the email point to unfamiliar or suspicious URLs"
                ],
                "correct": 2,
                "explanation": "While phishing emails may include company logos (which can be copied), proper personalization alone isn't conclusive. However, the other options are definite red flags. Always verify suspicious emails through official channels."
            },
            {
                "id": 2,
                "question": "You receive an email from your 'bank' asking you to verify your account by clicking a link. What should you do?",
                "options": [
                    "Click the link immediately to avoid account suspension",
                    "Reply to the email asking if it's legitimate",
                    "Contact your bank directly using the phone number on their official website",
                    "Forward the email to your friends to warn them"
                ],
                "correct": 2,
                "explanation": "Always contact financial institutions directly using verified contact information from their official website, not from the email. Never click suspicious links."
            },
            {
                "id": 3,
                "question": "What is 'spear phishing'?",
                "options": [
                    "A phishing attack targeting a specific individual or organization",
                    "A type of fishing technique used by hackers",
                    "Phishing emails that contain malware attachments",
                    "Mass phishing campaigns sent to millions of people"
                ],
                "correct": 0,
                "explanation": "Spear phishing is a targeted attack directed at specific individuals or companies, often using personalized information to appear more legitimate and convincing."
            },
            {
                "id": 4,
                "question": "You hover over a link in an email that says 'www.paypal.com' but the actual URL shows 'www.paypa1.com'. What does this indicate?",
                "options": [
                    "It's a legitimate PayPal link with a typo",
                    "It's a phishing attempt using a lookalike domain",
                    "Your browser is displaying the link incorrectly",
                    "PayPal changed their domain name"
                ],
                "correct": 1,
                "explanation": "This is a classic phishing technique called 'typosquatting' where attackers register domain names that look similar to legitimate sites (using '1' instead of 'l'). Always verify the actual URL before clicking."
            },
            {
                "id": 5,
                "question": "What is 'whaling' in the context of phishing?",
                "options": [
                    "Phishing attacks targeting marine biologists",
                    "Large-scale phishing campaigns affecting millions",
                    "Targeted attacks on high-profile executives or senior officials",
                    "Phishing emails containing whale images"
                ],
                "correct": 2,
                "explanation": "Whaling is a type of spear phishing that specifically targets high-profile individuals like CEOs, CFOs, or government officials. These attacks are highly sophisticated and personalized."
            },
            {
                "id": 6,
                "question": "An email claims you've won a lottery you never entered and asks for your bank details to transfer the prize. This is most likely:",
                "options": [
                    "A legitimate lottery win you forgot about",
                    "An advance-fee scam (419 scam)",
                    "A mistake sent to the wrong person",
                    "A tax refund notification"
                ],
                "correct": 1,
                "explanation": "This is a classic advance-fee scam where attackers promise money but require payment or personal information first. You cannot win a lottery you didn't enter. Legitimate organizations never ask for bank details via email."
            },
            {
                "id": 7,
                "question": "Which email characteristic is the STRONGEST indicator of a phishing attempt?",
                "options": [
                    "The email was sent during off-hours",
                    "The sender's domain doesn't match the company name",
                    "The email contains images and logos",
                    "The message is short and concise"
                ],
                "correct": 1,
                "explanation": "A mismatched domain (e.g., amazon@secure-login.com instead of @amazon.com) is the strongest technical indicator of phishing. While other factors can be suspicious, domain verification is most reliable."
            },
            {
                "id": 8,
                "question": "What should you do if you accidentally clicked a link in a phishing email?",
                "options": [
                    "Do nothing and hope for the best",
                    "Immediately disconnect from the internet and change your passwords",
                    "Delete the email and forget about it",
                    "Reply to the email asking them to stop"
                ],
                "correct": 1,
                "explanation": "If you clicked a phishing link: 1) Disconnect from internet to stop data transmission, 2) Run antivirus scan, 3) Change passwords on a different device, 4) Report to IT/security team, 5) Monitor accounts for suspicious activity."
            },
            {
                "id": 9,
                "question": "An email passes all technical checks (correct domain, HTTPS, etc.) but still feels suspicious. What should you do?",
                "options": [
                    "Trust your technical checks and proceed",
                    "Trust your instincts and verify through an independent channel",
                    "Ignore it completely",
                    "Click the link but don't enter any information"
                ],
                "correct": 1,
                "explanation": "Even if technical indicators seem legitimate, trust your instincts. Sophisticated attackers can compromise legitimate accounts. Always verify through independent channels (phone call, separate website visit) for sensitive requests."
            },
            {
                "id": 10,
                "question": "What is 'clone phishing'?",
                "options": [
                    "Phishing emails sent by identical twins",
                    "Creating duplicate websites to steal credentials",
                    "Copying a legitimate email and replacing links with malicious ones",
                    "Multiple phishing emails sent simultaneously"
                ],
                "correct": 2,
                "explanation": "Clone phishing involves copying a legitimate email the victim previously received, replacing legitimate links/attachments with malicious ones, and resending it from a spoofed address claiming it's a resend or update."
            },
            {
                "id": 11,
                "question": "What is the BEST way to verify if a security alert email from 'Microsoft' is legitimate?",
                "options": [
                    "Check if the email has the Microsoft logo",
                    "Look for spelling and grammar errors only",
                    "Log into your Microsoft account directly through a browser (not email link) to check",
                    "Call the phone number provided in the email"
                ],
                "correct": 2,
                "explanation": "Always go directly to the service through your browser or official app, never through email links. Logos can be copied, grammar can be perfect, and phone numbers can be fake."
            },
            {
                "id": 12,
                "question": "An email claims to be from your company's HR department with an 'urgent' password reset link. The sender is hr@your-company.com but you notice the actual email domain is hr@your-c0mpany.com. This is:",
                "options": [
                    "Legitimate - HR often uses alternative email addresses",
                    "A typosquatting phishing attempt using a lookalike domain",
                    "Just a typo in the company email system",
                    "An internal test of security awareness"
                ],
                "correct": 1,
                "explanation": "The '0' instead of 'o' is typosquatting - registering domains that look similar to legitimate ones. This is a sophisticated phishing attempt. Always verify the exact domain spelling."
            },
            {
                "id": 13,
                "question": "You receive a LinkedIn message from a 'recruiter' offering a high-paying job and asking you to click a link to apply. What's the safest approach?",
                "options": [
                    "Click the link - it's on LinkedIn so it's safe",
                    "Research the company independently, verify the recruiter, and apply through official channels",
                    "Reply with your resume immediately",
                    "Share the opportunity with friends first"
                ],
                "correct": 1,
                "explanation": "LinkedIn and other social platforms are increasingly used for phishing. Verify the company exists, search for the recruiter on the company's official site, and apply through official job postings only."
            },
            {
                "id": 14,
                "question": "What is 'CEO fraud' or 'whale phishing'?",
                "options": [
                    "Phishing attacks by company CEOs",
                    "Attacks targeting or impersonating senior executives for financial fraud",
                    "Phishing emails about whales and marine life",
                    "Fraudulent job offers from fake CEOs"
                ],
                "correct": 1,
                "explanation": "CEO fraud/whaling targets executives or impersonates them to authorize fraudulent wire transfers or steal sensitive data. Attackers research victims extensively and craft highly convincing emails."
            },
            {
                "id": 15,
                "question": "An email claims your cloud storage is 95% full and you need to 'upgrade now' by clicking a link. What should make you suspicious?",
                "options": [
                    "The urgency and request to click a link rather than logging in normally",
                    "Cloud services never send storage notifications",
                    "The mention of percentage (95%)",
                    "Nothing - this is always legitimate"
                ],
                "correct": 0,
                "explanation": "Urgency tactics combined with embedded links are red flags. Legitimate services show storage warnings when you log in normally. Always access your account directly through bookmarks or typing the URL."
            }
        ]
    },
    "password": {
        "title": "Password Security Quiz",
        "description": "Evaluate your knowledge of password best practices",
        "questions": [
            {
                "id": 1,
                "question": "Which of the following is the STRONGEST password?",
                "options": [
                    "Password123!",
                    "JohnSmith1985",
                    "Tr!cky$Phr@se2024$",
                    "ilovemydog"
                ],
                "correct": 2,
                "explanation": "A strong password combines uppercase and lowercase letters, numbers, and special characters, while avoiding common words or personal information. The third option demonstrates this best."
            },
            {
                "id": 2,
                "question": "How often should you change your passwords?",
                "options": [
                    "Every 30 days without exception",
                    "Only when there's a security breach or suspected compromise",
                    "Never, as long as it's strong",
                    "Every year on your birthday"
                ],
                "correct": 1,
                "explanation": "Modern security guidance suggests changing passwords only when necessary (breach, compromise, or shared). Frequent forced changes often lead to weaker passwords. Focus on strong, unique passwords with 2FA."
            },
            {
                "id": 3,
                "question": "What is two-factor authentication (2FA)?",
                "options": [
                    "Using two different passwords for the same account",
                    "Requiring two forms of verification to access an account",
                    "Having two separate email accounts",
                    "Logging in twice to confirm identity"
                ],
                "correct": 1,
                "explanation": "Two-factor authentication requires two different types of verification (e.g., password + phone code) to access an account, significantly improving security."
            },
            {
                "id": 4,
                "question": "What is the minimum recommended password length for important accounts?",
                "options": [
                    "8 characters",
                    "10 characters",
                    "12-16 characters",
                    "6 characters"
                ],
                "correct": 2,
                "explanation": "Security experts now recommend passwords of at least 12-16 characters. Longer passwords are exponentially harder to crack, even without complex character requirements."
            },
            {
                "id": 5,
                "question": "Which of these is the BEST way to create a memorable yet secure password?",
                "options": [
                    "Use your pet's name with your birth year",
                    "Create a passphrase from a sentence you'll remember",
                    "Use the same password everywhere but make it complex",
                    "Write down a random string and keep it in your wallet"
                ],
                "correct": 1,
                "explanation": "Passphrases like 'Coffee!Mornings@7am' are strong, memorable, and hard to crack. They combine length (good) with personal meaning (memorable) while avoiding predictable personal information."
            },
            {
                "id": 6,
                "question": "You're using a password manager. What should your master password be like?",
                "options": [
                    "Simple and easy to remember since it's the only one",
                    "Extremely strong and unique - it protects all your other passwords",
                    "The same as your email password for convenience",
                    "A short phrase you use for multiple important accounts"
                ],
                "correct": 1,
                "explanation": "Your master password is the key to all your passwords. It must be extremely strong (16+ characters), unique, memorable, and NEVER reused. Consider using a long passphrase with personal but non-obvious meaning."
            },
            {
                "id": 7,
                "question": "What is 'password hashing'?",
                "options": [
                    "Scrambling passwords into unreadable format for storage",
                    "Creating passwords using the # symbol",
                    "Sharing passwords through encrypted messages",
                    "Breaking passwords into smaller parts"
                ],
                "correct": 0,
                "explanation": "Password hashing is a one-way cryptographic function that converts passwords into fixed-length strings. Even if a database is breached, attackers can't easily reverse the hash to get original passwords."
            },
            {
                "id": 8,
                "question": "Which type of 2FA is considered MOST secure?",
                "options": [
                    "SMS text message codes",
                    "Email verification codes",
                    "Hardware security keys (like YubiKey)",
                    "Backup codes written on paper"
                ],
                "correct": 2,
                "explanation": "Hardware security keys are most secure as they're immune to phishing and SIM-swapping. SMS is vulnerable to interception. Email depends on email security. Hardware keys use cryptographic proof that can't be phished."
            },
            {
                "id": 9,
                "question": "What is a 'credential stuffing' attack?",
                "options": [
                    "Guessing passwords randomly until one works",
                    "Using leaked username/password pairs from one site to access other sites",
                    "Adding extra credentials to your account",
                    "Encrypting passwords multiple times"
                ],
                "correct": 1,
                "explanation": "Credential stuffing uses automated tools to try username/password combinations leaked from one breach on many other sites. This is why using unique passwords for each site is critical."
            },
            {
                "id": 10,
                "question": "Your colleague asks to borrow your password to access a shared system. What should you do?",
                "options": [
                    "Give them the password but ask them to keep it secret",
                    "Refuse and contact IT to set up proper shared access",
                    "Give them the password but change it afterward",
                    "Write it down for them instead of saying it aloud"
                ],
                "correct": 1,
                "explanation": "Never share passwords. Request proper account provisioning or shared credentials from IT. Password sharing violates security policies, creates audit issues, and makes you responsible for others' actions."
            },
            {
                "id": 11,
                "question": "Which password storage method is MOST secure?",
                "options": [
                    "Writing passwords in a notebook kept in your desk",
                    "Saving passwords in a browser without master password",
                    "Using a password manager with encryption and master password",
                    "Storing passwords in a plain text file on your computer"
                ],
                "correct": 2,
                "explanation": "Password managers use strong encryption (AES-256) and require a master password. Browser storage without master password is vulnerable. Plain text files and notebooks can be easily accessed by others."
            },
            {
                "id": 12,
                "question": "What makes passphrases like 'Correct-Horse-Battery-Staple' strong?",
                "options": [
                    "They use common dictionary words",
                    "They combine length (easy to remember) with randomness (hard to guess)",
                    "They don't contain numbers or special characters",
                    "They're from a famous comic"
                ],
                "correct": 1,
                "explanation": "Passphrases combine memorable words in random order, creating length (20+ chars) which is the primary defense against brute force. Adding numbers/symbols makes them even stronger: Correct-Horse-Battery-Staple-2024!"
            },
            {
                "id": 13,
                "question": "Your password manager is compromised. What should you do FIRST?",
                "options": [
                    "Delete the password manager immediately",
                    "Change your master password from a different, clean device",
                    "Change all stored passwords one by one",
                    "Contact the password manager company"
                ],
                "correct": 1,
                "explanation": "First, change the master password from a secure device to lock out attackers. Then systematically change all critical passwords (email, banking, work). Finally, scan for malware and enable 2FA everywhere."
            },
            {
                "id": 14,
                "question": "What is 'password spraying'?",
                "options": [
                    "Using special characters throughout a password",
                    "Trying commonly-used passwords across many accounts to avoid lockouts",
                    "Sharing passwords with multiple people",
                    "Creating passwords with random characters"
                ],
                "correct": 1,
                "explanation": "Password spraying tries common passwords (Password123, Welcome2024) across many accounts rather than many passwords on one account. This avoids account lockouts. Defense: use unique, strong passwords and monitor for unauthorized login attempts."
            },
            {
                "id": 15,
                "question": "Which factor in multi-factor authentication is LEAST secure against remote attacks?",
                "options": [
                    "Hardware security key (YubiKey)",
                    "Authenticator app (Google Authenticator)",
                    "SMS text message codes",
                    "Biometric authentication"
                ],
                "correct": 2,
                "explanation": "SMS is vulnerable to SIM swapping attacks where attackers convince your carrier to transfer your number. Hardware keys and authenticator apps are immune to remote interception. Always use app-based or hardware 2FA when available."
            }
        ]
    },
    "downloads": {
        "title": "Safe Downloads Quiz",
        "description": "Test your understanding of safe file download practices",
        "questions": [
            {
                "id": 1,
                "question": "You want to download a popular software. What's the safest approach?",
                "options": [
                    "Search Google and click the first result",
                    "Download from a torrent site for faster speed",
                    "Visit the official website of the software developer",
                    "Download from any site offering it for free"
                ],
                "correct": 2,
                "explanation": "Always download software from the official developer's website to avoid malware-infected copies from untrusted sources."
            },
            {
                "id": 2,
                "question": "Which file extension should raise immediate suspicion?",
                "options": [
                    "document.pdf",
                    "photo.jpg",
                    "report.pdf.exe",
                    "presentation.pptx"
                ],
                "correct": 2,
                "explanation": "Files with double extensions (like .pdf.exe) are a common tactic to hide executable malware. The real file type is determined by the last extension (.exe), which can run malicious code."
            },
            {
                "id": 3,
                "question": "Before opening a downloaded file, you should:",
                "options": [
                    "Open it immediately if it's from a friend",
                    "Scan it with antivirus software",
                    "Change the file extension to make it safer",
                    "Download it again to verify it's the same"
                ],
                "correct": 1,
                "explanation": "Always scan downloaded files with updated antivirus software before opening them, even from trusted sources, as accounts can be compromised."
            },
            {
                "id": 4,
                "question": "You receive an email attachment named 'Invoice_2024.pdf.exe'. What should you do?",
                "options": [
                    "Open it to check the invoice",
                    "Delete it immediately - it's likely malware",
                    "Forward it to your IT department first",
                    "Rename it to .pdf and then open it"
                ],
                "correct": 1,
                "explanation": "This double extension (.pdf.exe) is a classic malware disguise technique. Legitimate invoices are never .exe files. Delete it and report to IT if it claims to be from a business contact."
            },
            {
                "id": 5,
                "question": "What does HTTPS indicate when downloading files?",
                "options": [
                    "The file is virus-free",
                    "The connection between you and the server is encrypted",
                    "The website is legitimate and trustworthy",
                    "The download speed will be faster"
                ],
                "correct": 1,
                "explanation": "HTTPS only means the connection is encrypted - data can't be intercepted in transit. It doesn't guarantee the site is legitimate or the file is safe. Always verify the site's identity and scan downloads."
            },
            {
                "id": 6,
                "question": "You downloaded a 'video file' but it's only 50KB in size. What does this suggest?",
                "options": [
                    "It's a highly compressed video",
                    "It's likely not a real video file - possibly malware",
                    "Your download was interrupted",
                    "It's a streaming link file"
                ],
                "correct": 1,
                "explanation": "Video files are typically several megabytes or larger. A 50KB 'video' is suspiciously small and likely a malicious executable disguised with a video file icon. Don't open it."
            },
            {
                "id": 7,
                "question": "What is the safest way to download browser extensions/add-ons?",
                "options": [
                    "From third-party extension websites",
                    "From the official browser's extension store only",
                    "Through email links from developers",
                    "From software download sites like Download.com"
                ],
                "correct": 1,
                "explanation": "Always download extensions from official stores (Chrome Web Store, Firefox Add-ons, etc.). They have security reviews. Third-party sites may host malicious or modified versions."
            },
            {
                "id": 8,
                "question": "A pop-up claims your computer is infected and offers a free scanner download. You should:",
                "options": [
                    "Download it immediately to fix the problem",
                    "Close the pop-up and run your own trusted antivirus",
                    "Click to see what it detects first",
                    "Download it but don't install"
                ],
                "correct": 1,
                "explanation": "These are 'scareware' tactics. The pop-up is fake, and the 'scanner' is often malware itself. Close it, never download from pop-ups, and scan with your own trusted antivirus."
            },
            {
                "id": 9,
                "question": "What is 'drive-by download'?",
                "options": [
                    "Downloading files while driving",
                    "Malware automatically downloaded by visiting a compromised website",
                    "Downloading files from a USB drive",
                    "Fast download services"
                ],
                "correct": 1,
                "explanation": "Drive-by downloads exploit browser/plugin vulnerabilities to install malware without user interaction, just by visiting a compromised site. Keep browsers and plugins updated to prevent this."
            },
            {
                "id": 10,
                "question": "Before downloading open-source software from GitHub, what should you verify?",
                "options": [
                    "The number of stars and forks",
                    "Recent commits, issues, and community activity",
                    "Whether it has a fancy logo",
                    "If it's the first search result"
                ],
                "correct": 1,
                "explanation": "Check: recent commits (active maintenance), open issues (known problems), community size, official documentation, and developer reputation. Stars can be fake. Look for legitimate ongoing development."
            },
            {
                "id": 11,
                "question": "You're downloading a legitimate program but your antivirus flags it as a 'false positive'. What should you do?",
                "options": [
                    "Ignore the warning and run it anyway - it's a false positive",
                    "Research the specific warning, check file hash against official hash, and verify from multiple sources before deciding",
                    "Disable antivirus and try again",
                    "Delete it immediately without investigation"
                ],
                "correct": 1,
                "explanation": "While false positives happen, investigate thoroughly. Check official forums, compare file hash (SHA-256) with developer's website, scan with multiple AVs (VirusTotal), and research the specific detection. Never blindly disable security."
            },
            {
                "id": 12,
                "question": "What is a 'hash' in the context of file downloads, and why is it important?",
                "options": [
                    "A cooking technique",
                    "A unique fingerprint of a file that verifies it hasn't been modified",
                    "The download speed indicator",
                    "The file compression method"
                ],
                "correct": 1,
                "explanation": "A hash (like SHA-256) is a cryptographic fingerprint. Developers publish official hashes. After downloading, you compute the hash and compare - if they match, the file is authentic and unmodified. Mismatched hashes indicate tampering."
            },
            {
                "id": 13,
                "question": "You need software that's no longer available on the official site. What's the SAFEST approach?",
                "options": [
                    "Download from any mirror site you find",
                    "Use archive.org or contact the developer for legitimate alternatives",
                    "Download from torrent sites",
                    "Use the first Google search result"
                ],
                "correct": 1,
                "explanation": "Archive.org (Wayback Machine) sometimes has legitimate software archives. Contact developers for recommendations. Third-party sites often bundle legitimate software with malware. Consider if you truly need discontinued software."
            },
            {
                "id": 14,
                "question": "What is 'typosquatting' in relation to downloads?",
                "options": [
                    "Typing passwords incorrectly",
                    "Registering misspelled domain names to distribute malware",
                    "Compressing files incorrectly",
                    "Using wrong file extensions"
                ],
                "correct": 1,
                "explanation": "Typosquatting is registering domains similar to legitimate ones (gooogle.com, microsfot.com). Users who misspell URLs land on malicious sites offering infected downloads. Always verify URL spelling carefully."
            },
            {
                "id": 15,
                "question": "A website offers a 'codec' download to watch a video. This is:",
                "options": [
                    "Normal - videos need codecs",
                    "Likely malware - modern browsers have built-in codecs",
                    "Required for HD quality",
                    "A standard security update"
                ],
                "correct": 1,
                "explanation": "The 'codec download' scam was popular in the 2000s and still tricks users. Modern browsers (Chrome, Firefox, Safari) have all necessary codecs built-in. Any site requesting codec downloads is distributing malware."
            }
        ]
    },
    "social_engineering": {
        "title": "Social Engineering Defense Quiz",
        "description": "Assess your ability to recognize and defend against social engineering",
        "questions": [
            {
                "id": 1,
                "question": "Someone calls claiming to be from IT support and asks for your password to 'fix an issue'. What do you do?",
                "options": [
                    "Provide your password to be helpful",
                    "Ask them to verify their identity, then give the password",
                    "Tell them you'll call IT back using the official company number",
                    "Give them a fake password to test if they're legitimate"
                ],
                "correct": 2,
                "explanation": "Legitimate IT staff will NEVER ask for your password. Always verify by calling back using official contact information from your company directory."
            },
            {
                "id": 2,
                "question": "What is 'pretexting' in social engineering?",
                "options": [
                    "Sending text messages with malicious links",
                    "Creating a fabricated scenario to manipulate someone into divulging information",
                    "Writing fake reviews about a company",
                    "Testing security systems before an attack"
                ],
                "correct": 1,
                "explanation": "Pretexting involves creating a false scenario or identity to build trust and manipulate victims into revealing sensitive information."
            },
            {
                "id": 3,
                "question": "An executive urgently emails you requesting an immediate wire transfer. What's your best response?",
                "options": [
                    "Process it immediately - executives are busy",
                    "Verify the request through a separate communication channel (phone call)",
                    "Reply asking for more details",
                    "Forward it to your personal email to handle after work"
                ],
                "correct": 1,
                "explanation": "This is a common 'CEO fraud' or 'Business Email Compromise' attack. Always verify urgent financial requests through a separate, verified communication channel."
            },
            {
                "id": 4,
                "question": "Someone follows you into a secure building without scanning their badge. This is called:",
                "options": [
                    "Carpooling",
                    "Tailgating or piggybacking",
                    "Friendly following",
                    "Badge sharing"
                ],
                "correct": 1,
                "explanation": "Tailgating (or piggybacking) is when unauthorized people follow authorized personnel into restricted areas. Always ensure doors close behind you and politely ask followers to use their own credentials."
            },
            {
                "id": 5,
                "question": "A caller claims to be conducting a 'security audit' and asks about your company's firewall configuration. You should:",
                "options": [
                    "Provide the information to help with the audit",
                    "Refuse and verify their identity through official IT channels",
                    "Give partial information to test their knowledge",
                    "Transfer them to your manager"
                ],
                "correct": 1,
                "explanation": "Legitimate security audits are coordinated through official channels and never request sensitive information via unsolicited calls. This is likely reconnaissance for an attack."
            },
            {
                "id": 6,
                "question": "What is 'baiting' in social engineering?",
                "options": [
                    "Offering something enticing to trick victims into compromising security",
                    "Fishing for passwords using fake websites",
                    "Leaving traps in code",
                    "Testing employee honesty"
                ],
                "correct": 0,
                "explanation": "Baiting offers something attractive (free USB drive, movie download, prize) to lure victims into taking an action that compromises security, like inserting infected USB drives or downloading malware."
            },
            {
                "id": 7,
                "question": "You find a USB drive in the parking lot labeled 'Employee Salary Information'. What should you do?",
                "options": [
                    "Plug it into your work computer to find the owner",
                    "Take it home and check it on your personal computer",
                    "Report it to IT security without plugging it in",
                    "Leave it where you found it"
                ],
                "correct": 2,
                "explanation": "Abandoned USB drives are a classic baiting technique. They may contain malware that auto-executes when plugged in. Never insert unknown USB drives - report them to IT security."
            },
            {
                "id": 8,
                "question": "What is 'quid pro quo' in social engineering?",
                "options": [
                    "Exchanging passwords with colleagues",
                    "Offering a service or benefit in exchange for information or access",
                    "Latin phrase meaning 'trust no one'",
                    "A type of encryption algorithm"
                ],
                "correct": 1,
                "explanation": "Quid pro quo attacks offer a benefit (tech support, prize, service) in exchange for information or actions. Example: 'I'll fix your computer if you give me your login' or fake surveys offering prizes for data."
            },
            {
                "id": 9,
                "question": "An attacker researches your social media to gather information for a targeted attack. This reconnaissance is called:",
                "options": [
                    "Social networking",
                    "OSINT (Open Source Intelligence)",
                    "Friendly stalking",
                    "Profile optimization"
                ],
                "correct": 1,
                "explanation": "OSINT involves gathering publicly available information (social media, company websites, professional profiles) to craft convincing social engineering attacks. Limit public personal/professional information sharing."
            },
            {
                "id": 10,
                "question": "You receive a call from 'Microsoft' saying your computer has viruses and they need remote access to fix it. This is:",
                "options": [
                    "Legitimate Microsoft support",
                    "A tech support scam",
                    "Automatic virus detection system",
                    "Required maintenance"
                ],
                "correct": 1,
                "explanation": "Microsoft never makes unsolicited calls about viruses. This is a classic tech support scam where attackers gain remote access to install malware or steal information. Hang up and report it."
            },
            {
                "id": 11,
                "question": "What is 'shoulder surfing'?",
                "options": [
                    "Surfing the internet at work",
                    "Watching someone's screen or keyboard to steal information",
                    "Looking over code reviews",
                    "Browsing social media profiles"
                ],
                "correct": 1,
                "explanation": "Shoulder surfing is observing someone entering passwords, PINs, or viewing sensitive information. Use privacy screens, be aware of surroundings, and shield keypads when entering credentials."
            },
            {
                "id": 12,
                "question": "An attacker impersonates a delivery person to gain physical access to your office. This technique is called:",
                "options": [
                    "Package interception",
                    "Impersonation or pretexting",
                    "Delivery fraud",
                    "Physical phishing"
                ],
                "correct": 1,
                "explanation": "Impersonation involves posing as someone with legitimate access (delivery person, maintenance, contractor). Always verify identification, don't hold doors for unknown people, and report suspicious individuals."
            },
            {
                "id": 13,
                "question": "An attacker calls claiming to be from your company's IT department doing a 'security audit'. They ask which antivirus software you use. Should you answer?",
                "options": [
                    "Yes - it's just the software name, not sensitive",
                    "No - even benign information helps attackers build profiles and plan attacks",
                    "Yes, but only if they provide a ticket number",
                    "Answer but ask for their name first"
                ],
                "correct": 1,
                "explanation": "All information helps attackers. Knowing your antivirus helps them craft malware to evade it. Legitimate IT already knows your software configuration. Verify identity through official channels before discussing any system details."
            },
            {
                "id": 14,
                "question": "What is 'dumpster diving' in social engineering?",
                "options": [
                    "Searching trash for confidential documents",
                    "Looking through social media posts",
                    "Diving into company databases",
                    "Collecting email addresses from websites"
                ],
                "correct": 0,
                "explanation": "Dumpster diving is literally searching through trash for printed documents, sticky notes with passwords, organizational charts, or any information useful for attacks. Defense: shred sensitive documents, secure disposal, clean desk policy."
            },
            {
                "id": 15,
                "question": "You receive a calendar invitation from an unknown sender with a link in the event details. What should you do?",
                "options": [
                    "Accept the invitation to see what it's about",
                    "Delete it without opening and report as spam",
                    "Click the link to unsubscribe",
                    "Decline and reply asking who they are"
                ],
                "correct": 1,
                "explanation": "Calendar invitation spam/phishing is growing. Accepting might trigger read receipts or download malware. Links may be malicious. Don't interact - delete and report. Configure calendar to only accept invitations from contacts."
            }
        ]
    }
}


def get_quiz(topic):
    """Return quiz dict for the given topic, or None if not found."""
    return QUIZ_DATA.get(topic)


def get_all_topics():
    """Return list of topic keys."""
    return list(QUIZ_DATA.keys())

