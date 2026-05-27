import imaplib
import poplib
import email
import re
import asyncio
import logging
from datetime import datetime, timedelta

logger = logging.getLogger("OTPFetcher")

async def fetch_otp_from_email(email_user, email_pass, imap_server=None):
    """
    Connects to an email account via POP3 or IMAP and attempts to find a recent OTP code.
    Wrapped in asyncio.to_thread to prevent blocking the event loop.
    """
    return await asyncio.to_thread(_sync_fetch_otp, email_user, email_pass, imap_server)

def _sync_fetch_otp(email_user, email_pass, imap_server=None):
    if imap_server and imap_server.lower().startswith("pop."):
        return _sync_fetch_otp_pop3(email_user, email_pass, imap_server)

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

        # 2. Search for recent unread emails (last 24 hours)
        date = (datetime.now() - timedelta(days=1)).strftime("%d-%b-%Y")
        _, data = mail.search(None, f'(SINCE "{date}")')
        
        mail_ids = data[0].split()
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

def _extract_otp_from_message(raw_message):
    msg = email.message_from_bytes(raw_message)
    subject = str(msg["Subject"])
    body = ""

    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                body = part.get_payload(decode=True).decode(errors="replace")
                break
    else:
        payload = msg.get_payload(decode=True)
        if payload:
            body = payload.decode(errors="replace")

    otp_pattern = re.compile(r'\b(\d{6})\b')
    match = otp_pattern.search(body) or otp_pattern.search(subject)
    return match.group(1) if match else None

def _sync_fetch_otp_pop3(email_user, email_pass, pop3_server="pop.gmail.com"):
    try:
        mail = poplib.POP3_SSL(pop3_server)
        mail.user(email_user)
        mail.pass_(email_pass)

        count, _ = mail.stat()
        start = max(1, count - 20)
        for idx in range(count, start - 1, -1):
            _, lines, _ = mail.retr(idx)
            raw = b"\n".join(lines)
            code = _extract_otp_from_message(raw)
            if code:
                logger.info("Successfully fetched OTP from POP3")
                mail.quit()
                return code

        mail.quit()
        return None
    except Exception as e:
        logger.error(f"Failed to fetch OTP via POP3: {str(e)}")
        return None
