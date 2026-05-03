import imaplib, email, os
from dotenv import load_dotenv

load_dotenv()

def get_attachments():
    mail = imaplib.IMAP4_SSL(os.getenv("IMAP_SERVER"))
    mail.login(os.getenv("EMAIL_USER"), os.getenv("EMAIL_PASS"))
    mail.select("inbox")

    _, messages = mail.search(None, '(UNSEEN SUBJECT "Invoice")')
    
    downloaded_files = []
    for num in messages[0].split():
        _, data = mail.fetch(num, "(RFC822)")
        msg = email.message_from_bytes(data[0][1])
        for part in msg.walk():
            if part.get_content_maintype() == 'multipart' or part.get("Content-Disposition") is None:
                continue
            filename = part.get_filename()
            if filename:
                filepath = os.path.join("data/input", filename)
                with open(filepath, "wb") as f:
                    f.write(part.get_payload(decode=True))
                downloaded_files.append(filepath)
    mail.logout()
    return downloaded_files