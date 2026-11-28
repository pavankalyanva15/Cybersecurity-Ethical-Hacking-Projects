#!/usr/bin/env python3
"""
PASSWORD STRENGTH ANALYZER
Cybersecurity Project 1
Analyzes password strength and provides feedback
"""

import re
import string

class PasswordAnalyzer:
    def __init__(self):
        self.score = 0
        self.feedback = []
        self.strength_level = ""
    
    def analyze(self, password):
        """Analyze password and return results"""
        self.score = 0
        self.feedback = []
        
        if not password:
            return {"error": "Password cannot be empty"}
        
        # Length check (1-30 points)
        if len(password) >= 8:
            self.score += 10
            self.feedback.append("✓ Length is adequate (8+ characters)")
        elif len(password) >= 6:
            self.score += 5
            self.feedback.append("⚠ Length is acceptable but could be longer (use 8+)")
        else:
            self.feedback.append("✗ Password too short (minimum 8 characters)")
        
        # Bonus for very long passwords
        if len(password) >= 12:
            self.score += 10
            self.feedback.append("✓ Excellent length (12+ characters)")
        if len(password) >= 16:
            self.score += 10
            self.feedback.append("✓ Very strong length (16+ characters)")
        
        # Uppercase letters check (10 points)
        if re.search(r'[A-Z]', password):
            self.score += 10
            self.feedback.append("✓ Contains uppercase letters (A-Z)")
        else:
            self.feedback.append("✗ Missing uppercase letters (add A-Z)")
        
        # Lowercase letters check (10 points)
        if re.search(r'[a-z]', password):
            self.score += 10
            self.feedback.append("✓ Contains lowercase letters (a-z)")
        else:
            self.feedback.append("✗ Missing lowercase letters (add a-z)")
        
        # Numbers check (10 points)
        if re.search(r'\d', password):
            self.score += 10
            self.feedback.append("✓ Contains numbers (0-9)")
        else:
            self.feedback.append("✗ Missing numbers (add 0-9)")
        
        # Special characters check (20 points)
        if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
            self.score += 20
            self.feedback.append("✓ Contains special characters (!@#$%^&*)")
        else:
            self.feedback.append("⚠ Missing special characters (add !@#$%^&* for extra security)")
        
        # Check for common patterns (deduct points)
        if self.has_common_pattern(password):
            self.score -= 10
            self.feedback.append("✗ Contains common patterns (123, abc, etc) - avoid predictable sequences")
        
        # Check for repeated characters (deduct points)
        if self.has_repeated_chars(password):
            self.score -= 5
            self.feedback.append("⚠ Contains repeated characters (reduce repetition)")
        
        # Cap score at 100
        self.score = min(self.score, 100)
        self.score = max(self.score, 0)
        
        # Determine strength level
        self.determine_strength()
        
        return self.get_result()
    
    def has_common_pattern(self, password):
        """Check for common patterns"""
        common_patterns = ['123', '234', '345', '456', '567', '678', '789', '890',
                          'abc', 'bcd', 'cde', 'def', 'efg', 'fgh', 'ghi', 'hij',
                          '000', '111', '222', '333', '444', '555', '666', '777', '888', '999',
                          'aaa', 'bbb', 'ccc', 'ddd', 'eee', 'fff', 'ggg', 'hhh']
        
        password_lower = password.lower()
        for pattern in common_patterns:
            if pattern in password_lower:
                return True
        return False
    
    def has_repeated_chars(self, password):
        """Check for repeated consecutive characters"""
        for i in range(len(password) - 2):
            if password[i] == password[i+1] == password[i+2]:
                return True
        return False
    
    def determine_strength(self):
        """Determine password strength level"""
        if self.score >= 80:
            self.strength_level = "VERY STRONG 💪"
        elif self.score >= 60:
            self.strength_level = "STRONG ✓"
        elif self.score >= 40:
            self.strength_level = "FAIR ⚠"
        elif self.score >= 20:
            self.strength_level = "WEAK ✗"
        else:
            self.strength_level = "VERY WEAK ✗✗"
    
    def get_result(self):
        """Return analysis results"""
        return {
            "password_length": len(self.feedback[0].split()[-1]) if self.feedback else 0,
            "score": self.score,
            "strength": self.strength_level,
            "feedback": self.feedback
        }


def display_results(password, result):
    """Display results in formatted way"""
    print("\n" + "="*60)
    print("PASSWORD STRENGTH ANALYSIS REPORT")
    print("="*60)
    print(f"\nPassword Length: {len(password)} characters")
    print(f"Strength Score: {result['score']}/100")
    print(f"Strength Level: {result['strength']}")
    print("\n" + "-"*60)
    print("DETAILED FEEDBACK:")
    print("-"*60)
    for item in result['feedback']:
        print(f"  {item}")
    print("\n" + "-"*60)
    print("RECOMMENDATIONS:")
    print("-"*60)
    
    if result['score'] < 80:
        if "✗ Missing uppercase" in " ".join(result['feedback']):
            print("  • Add uppercase letters (A-Z)")
        if "✗ Missing lowercase" in " ".join(result['feedback']):
            print("  • Add lowercase letters (a-z)")
        if "✗ Missing numbers" in " ".join(result['feedback']):
            print("  • Add numbers (0-9)")
        if "✗ Missing special" in " ".join(result['feedback']):
            print("  • Add special characters (!@#$%^&*)")
        if "✗ Password too short" in " ".join(result['feedback']):
            print("  • Use at least 12-16 characters")
        if result['score'] < 40:
            print("  • This password is NOT recommended for important accounts")
    else:
        print("  ✓ This password is strong! Use it for important accounts.")
    
    print("\n" + "="*60 + "\n")


def main():
    """Main program"""
    print("\n" + "="*60)
    print("PASSWORD STRENGTH ANALYZER")
    print("Cybersecurity Project 1")
    print("="*60)
    
    while True:
        password = input("\nEnter password to analyze (or 'quit' to exit): ")
        
        if password.lower() == 'quit':
            print("\nThank you for using Password Strength Analyzer!")
            break
        
        analyzer = PasswordAnalyzer()
        result = analyzer.analyze(password)
        
        if "error" in result:
            print(f"\nError: {result['error']}")
        else:
            display_results(password, result)


if __name__ == "__main__":
    main()
