import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

from PythonScripts.pyaimms_bridge import aimms_model


def send_email():
    """Sends the email described by the sp_mail* string parameters in AIMMS."""
    try:
        msg = EmailMessage()
        msg["From"] = aimms_model.sp_mailFrom.data()
        msg["To"] = aimms_model.sp_mailTo.data()
        msg["Subject"] = aimms_model.sp_mailSubject.data()

        html = aimms_model.sp_mailBodyHtml.data()
        msg.set_content("Please view this email in an HTML-capable email client.")
        msg.add_alternative(html, subtype="html")

        attachment = aimms_model.sp_mailAttachment.data()
        if attachment:
            path = Path(attachment)
            msg.add_attachment(path.read_bytes(), maintype="application",
                               subtype="octet-stream", filename=path.name)

        with smtplib.SMTP(os.environ["SMTP_HOST"], int(os.environ.get("SMTP_PORT", "587"))) as server:
            server.starttls()
            server.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
            server.send_message(msg)

        aimms_model.sp_mailStatus.assign("OK")
    except Exception as e:
        aimms_model.sp_mailStatus.assign(str(e))