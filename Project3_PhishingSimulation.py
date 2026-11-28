#!/usr/bin/env python3
"""
PHISHING EMAIL SIMULATION AND AWARENESS QUIZ
Cybersecurity Project 3
Teaches users to identify phishing emails through interactive quiz
"""

class PhishingEmail:
    """Represents a phishing email sample"""
    def __init__(self, email_id, sender, subject, body, is_phishing, red_flags):
        self.email_id = email_id
        self.sender = sender
        self.subject = subject
        self.body = body
        self.is_phishing = is_phishing
        self.red_flags = red_flags


class PhishingQuiz:
    """Phishing awareness quiz system"""
    
    def __init__(self):
        self.emails = self.create_email_database()
        self.score = 0
        self.total = 0
        self.results = []
    
    def create_email_database(self):
        """Create a database of phishing and legitimate emails"""
        emails = [
            PhishingEmail(
                1,
                "support@amaz0n-verify.com",
                "⚠️ URGENT: Verify Your Account Immediately!",
                """Dear Customer,

Your Amazon account has been compromised! Click the link below to verify your identity immediately:
[Verify Account](http://amaz0n-verify.com/login.php?id=123)

This is urgent and your account will be suspended if you don't respond within 24 hours.

Amazon Security Team""",
                True,
                [
                    "Suspicious sender email domain (amaz0n-verify instead of amazon.com)",
                    "Uses urgency and threats ('compromised', 'suspended')",
                    "Asks to click link to enter credentials",
                    "Poor formatting and grammar",
                    "Generic greeting 'Dear Customer'",
                    "Link doesn't match real Amazon domain"
                ]
            ),
            
            PhishingEmail(
                2,
                "billing@company.com",
                "Q3 Expense Report Submission Required",
                """Hi Team,

Please submit your Q3 expense reports through our internal system by Friday, September 29.

Login to your account here: https://company.com/expenses
(You'll receive an email with your login link within 5 minutes)

For questions, contact our Finance team at ext. 5555.

Best regards,
Finance Department
Company Inc.""",
                False,
                []
            ),
            
            PhishingEmail(
                3,
                "no-reply@paypa1.com",
                "Limited Time: Confirm Your PayPal Seller Account",
                """Hello,

Your PayPal account activity is limited. Confirm your account details NOW:
Click: http://paypa1-confirm.suspicious.site/verify

Username: [____]
Password: [____]
Card Details: [____]

Update within 12 hours or lose access!

PayPal Security""",
                True,
                [
                    "Sender uses 'paypa1' (number 1) instead of 'paypal' (letter L)",
                    "Creates false urgency (12 hours)",
                    "Asks for sensitive info (password, card details)",
                    "Suspicious domain name",
                    "Generic greeting",
                    "Poor HTML/formatting"
                ]
            ),
            
            PhishingEmail(
                4,
                "hr-director@company.com",
                "Employee Benefits Enrollment - Action Required",
                """Dear [Employee Name],

It's time to enroll in our 2026 benefits. You can access enrollment through our HR portal:

1. Go to https://company-benefits.company.com
2. Login with your company credentials
3. Complete enrollment by October 15

If you have questions, visit our HR portal FAQ or contact HR at hr@company.com.

Kind regards,
Human Resources Department
Company Inc.

---
This is a secure internal communication from company.com.""",
                False,
                []
            ),
            
            PhishingEmail(
                5,
                "admin@microsoft-update.net",
                "🚨 CRITICAL: Windows Security Update Required!",
                """ALERT! Your computer has been infected with malware!

Download the security patch IMMEDIATELY:
[DOWNLOAD ANTIVIRUS FIX](http://microsoft-update.net/malware-fix.exe)

Your files are at risk! Act now!

Microsoft Windows Security Center""",
                True,
                [
                    "Suspicious domain (microsoft-update.net not microsoft.com)",
                    "ALL CAPS with excessive exclamation marks",
                    "Creates fear ('infected', 'at risk')",
                    "Asks to download executable file",
                    "Impersonates Microsoft",
                    "Generic greeting, no personalization"
                ]
            ),
            
            PhishingEmail(
                6,
                "noreply@linkedin.com",
                "A potential connection viewed your profile",
                """Hi there,

Someone from Google viewed your profile:
[VIEW PROFILE]

Check out this opportunity to expand your network!

Best,
LinkedIn Team

---
© 2026 LinkedIn Corporation, 2029 Steuart Street, San Francisco, CA 94105, USA""",
                False,
                []
            ),
            
            PhishingEmail(
                7,
                "ceo@companmy.net",
                "Urgent Money Transfer Request",
                """Hello,

I need your immediate assistance with a confidential business matter. 

Please wire $50,000 to this account by end of business today:
Bank: First National Bank
Account: 123456789
Routing: 987654321

Do not discuss this with anyone else. Reply when done.

CEO""",
                True,
                [
                    "Sender domain has typo (companmy.net)",
                    "Requests urgent money transfer",
                    "Asks for secrecy ('do not discuss')",
                    "Generic signature",
                    "Suspicious urgency",
                    "CEO impersonation (common CEO fraud/BEC)"
                ]
            ),
            
            PhishingEmail(
                8,
                "support@company-support.org",
                "Your Recent Purchase Receipt - Order #2026-123456",
                """Thank you for your order!

Order Details:
- Order ID: 2026-123456
- Date: September 25, 2026
- Amount: $87.50
- Status: Processing

View your order: https://company.com/orders/2026-123456

If you have questions, reply to this email or contact us at support@company.com.

Company Support Team""",
                False,
                []
            ),
            
            PhishingEmail(
                9,
                "alert@apple-securityy.tk",
                "Your Apple ID will be closed in 24 HOURS!",
                """⚠️ ACCOUNT CLOSURE WARNING ⚠️

Your Apple ID has unusual activity. Your account will be CLOSED in 24 HOURS!

ACT NOW: https://apple-securityy.tk/verify?id=abc123

Provide:
- Email
- Password
- Credit card
- Social Security Number

APPLE SECURITY TEAM""",
                True,
                [
                    "Suspicious domain (apple-securityy.tk)",
                    "Creates extreme urgency (24 hours)",
                    "ALL CAPS text",
                    "Asks for sensitive personal information (SSN)",
                    "Impersonates Apple",
                    "Excessive warning symbols"
                ]
            ),
            
            PhishingEmail(
                10,
                "internals@company.com",
                "Meeting Minutes - Q3 Strategic Planning",
                """Team,

Attached are the meeting minutes from yesterday's Q3 strategic planning session.

Key Decisions:
- Budget approved for new department
- Expansion to 3 new markets
- Team restructuring effective Oct 1

Next meeting: Oct 1 at 2 PM, Conference Room A

Questions, please ask!

Management Team""",
                False,
                []
            )
        ]
        return emails
    
    def display_email(self, email):
        """Display an email for the quiz"""
        print("\n" + "="*70)
        print("EMAIL #" + str(email.email_id))
        print("="*70)
        print(f"FROM:    {email.sender}")
        print(f"SUBJECT: {email.subject}")
        print("-"*70)
        print("BODY:")
        print("-"*70)
        print(email.body)
        print("="*70)
    
    def ask_question(self, email):
        """Ask user to identify if email is phishing"""
        self.display_email(email)
        
        while True:
            answer = input("\nIs this email PHISHING? (y/n): ").lower().strip()
            if answer in ['y', 'n']:
                break
            print("Please enter 'y' for yes or 'n' for no.")
        
        user_answer = (answer == 'y')
        is_correct = user_answer == email.is_phishing
        
        # Store result
        self.total += 1
        if is_correct:
            self.score += 1
            result = "✓ CORRECT!"
        else:
            result = "✗ INCORRECT"
        
        self.results.append({
            'email_id': email.email_id,
            'correct': is_correct,
            'user_answer': 'Phishing' if user_answer else 'Legitimate',
            'actual': 'Phishing' if email.is_phishing else 'Legitimate'
        })
        
        print("\n" + "-"*70)
        print(result)
        print(f"Actual: {'PHISHING' if email.is_phishing else 'LEGITIMATE'}")
        
        if email.is_phishing and email.red_flags:
            print("\nRed Flags Found:")
            for flag in email.red_flags:
                print(f"  🚩 {flag}")
        
        if not is_correct:
            print(f"\n⚠️  This email is {'PHISHING' if email.is_phishing else 'LEGITIMATE'}.")
            if email.is_phishing and email.red_flags:
                print("You should have noticed:")
                for flag in email.red_flags:
                    print(f"  • {flag}")
        
        print("-"*70)
    
    def run_quiz(self):
        """Run the full quiz"""
        print("\n" + "="*70)
        print("PHISHING EMAIL SIMULATION AND AWARENESS QUIZ")
        print("Cybersecurity Project 3")
        print("="*70)
        print("\nYou will see 10 emails. Identify which are PHISHING and which are LEGITIMATE.")
        print("Look for red flags like:")
        print("  • Suspicious sender addresses")
        print("  • Urgency and threats")
        print("  • Requests for sensitive information")
        print("  • Grammar and formatting issues")
        print("  • Links that don't match the company domain")
        print("="*70)
        
        input("\nPress ENTER to start the quiz...")
        
        # Run through each email
        for email in self.emails:
            self.ask_question(email)
            if email != self.emails[-1]:  # Not the last email
                input("\nPress ENTER for next email...")
        
        # Display final results
        self.display_results()
    
    def display_results(self):
        """Display quiz results"""
        print("\n" + "="*70)
        print("QUIZ COMPLETE!")
        print("="*70)
        
        percentage = (self.score / self.total) * 100
        
        print(f"\nYour Score: {self.score}/{self.total} ({percentage:.1f}%)")
        
        if percentage >= 80:
            print("Rating: EXCELLENT! 🎉 You have strong phishing awareness!")
        elif percentage >= 60:
            print("Rating: GOOD! 👍 You identified most phishing emails correctly.")
        elif percentage >= 40:
            print("Rating: FAIR ⚠️  You need to be more careful. Review the red flags!")
        else:
            print("Rating: NEEDS IMPROVEMENT 📚 Study phishing techniques more carefully.")
        
        print("\n" + "-"*70)
        print("DETAILED RESULTS:")
        print("-"*70)
        
        for result in self.results:
            status = "✓" if result['correct'] else "✗"
            print(f"Email {result['email_id']}: {status} You said: {result['user_answer']} | "
                  f"Actually: {result['actual']}")
        
        print("\n" + "="*70)
        print("PHISHING PREVENTION TIPS:")
        print("="*70)
        print("""
1. VERIFY SENDER: Always check the full email address, not just the name
2. HOVER OVER LINKS: Before clicking, hover to see the actual URL
3. LOOK FOR URGENCY: Phishing emails often create pressure to act quickly
4. GRAMMAR CHECK: Phishing emails often have spelling/grammar errors
5. OFFICIAL DOMAINS: Real companies use their official domain (@company.com)
6. NEVER SHARE PASSWORDS: Legitimate companies never ask for passwords via email
7. LOOK FOR RED FLAGS: Unexpected attachments, requests for money, etc.
8. REPORT PHISHING: If you receive a phishing email, report it to IT
9. USE TWO-FACTOR AUTH: Enable 2FA to protect your accounts
10. KEEP SOFTWARE UPDATED: Update your browser and email client regularly
        """)
        print("="*70)
        
        # Save results
        save = input("\nSave results to file? (y/n): ").lower()
        if save == 'y':
            self.save_results()
    
    def save_results(self):
        """Save quiz results to file"""
        filename = "phishing_quiz_results.txt"
        
        with open(filename, 'w') as f:
            f.write("="*70 + "\n")
            f.write("PHISHING EMAIL QUIZ RESULTS\n")
            f.write("="*70 + "\n\n")
            
            percentage = (self.score / self.total) * 100
            f.write(f"Score: {self.score}/{self.total} ({percentage:.1f}%)\n\n")
            
            f.write("DETAILED RESULTS:\n")
            f.write("-"*70 + "\n")
            for result in self.results:
                status = "CORRECT" if result['correct'] else "INCORRECT"
                f.write(f"Email {result['email_id']}: {status}\n")
                f.write(f"  You said: {result['user_answer']}\n")
                f.write(f"  Actually: {result['actual']}\n")
            
        print(f"Results saved to {filename}")


def main():
    """Main program"""
    quiz = PhishingQuiz()
    quiz.run_quiz()


if __name__ == "__main__":
    main()
