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
            }
        ]
    }
}

def get_quiz(topic: str):
    return QUIZ_DATA.get(topic)

def get_all_topics():
    return list(QUIZ_DATA.keys())
