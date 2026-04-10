import imaplib
import email
import re
import time
import logging
from datetime import datetime, timedelta

logger = logging.getLogger("OTPFetcher")

def fetch_otp_from_email(email_user, email_pass, imap_server=None):
    """
    Connects to an email account via IMAP and attempts to find a recent OTP code.
    Automatically detects server if not provided.
    """
    if not imap_server:
        if "@gmail.com" in email_user.lower():
            imap_server = "imap.gmail.com"
        elif "@hotmail.com" in email_user.lower() or "@outlook.com" in email_user.lower():
            imap_server = "imap-mail.outlook.com"
        else:
            imap_server = "imap-mail.outlook.com" # Default fallback

    try:
        # 1. Connect and Login
        mail = imaplib.IMAP4_SSL(imap_server)
        mail.login(email_user, email_pass)
        mail.select("inbox")

        # 2. Search for recent unread emails (last 5 minutes)
        date = (datetime.now() - timedelta(days=1)).strftime("%d-%b-%Y")
        _, data = mail.search(None, f'(SINCE "{date}")')
        
        mail_ids = data[0].split()
        print(f"Found {len(mail_ids)} emails since {date}")
        if not mail_ids:
            return None

        # 3. Iterate from newest to oldest
        for m_id in reversed(mail_ids):
            _, msg_data = mail.fetch(m_id, "(RFC822)")
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    subject = str(msg["Subject"])
                    body = ""
                    
                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                body = part.get_payload(decode=True).decode()
                    else:
                        body = msg.get_payload(decode=True).decode()

                    # 4. Extract OTP (looks for 6-digit codes)
                    # Common patterns: "is 123456", "code: 123456", "Verification Code: 123456"
                    otp_pattern = re.compile(r'\b(\d{6})\b')
                    match = otp_pattern.search(body) or otp_pattern.search(subject)
                    
                    if match:
                        code = match.group(1)
                        logger.info(f"Successfully fetched OTP: {code}")
                        mail.logout()
                        return code

        mail.logout()
        return None
    except Exception as e:
        logger.error(f"Failed to fetch OTP: {str(e)}")
        return None

if __name__ == "__main__":
    # Test logic
    import sys
    if len(sys.argv) > 2:
        print(f"Testing OTP fetch for {sys.argv[1]}...")
        print(fetch_otp_from_email(sys.argv[1], sys.argv[2]))
