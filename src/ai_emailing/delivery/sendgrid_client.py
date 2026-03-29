from __future__ import annotations

from dataclasses import dataclass

from ai_emailing.config import AppConfig
from ai_emailing.models.digest import Recipient


@dataclass
class SendGridDigestSender:
    config: AppConfig

    def send_email(
        self,
        recipient: Recipient,
        subject: str,
        html_body: str,
        plain_text_body: str,
    ) -> int:
        if not self.config.sendgrid_api_key:
            raise ValueError("Missing SENDGRID_API_KEY in environment.")
        if not self.config.sendgrid_from_email:
            raise ValueError("Missing SENDGRID_FROM_EMAIL in environment.")

        import sendgrid
        from sendgrid.helpers.mail import Content, Email, Mail, To

        client = sendgrid.SendGridAPIClient(api_key=self.config.sendgrid_api_key)
        from_email = Email(self.config.sendgrid_from_email, self.config.sendgrid_from_name)
        to_email = To(recipient.email, recipient.name)

        mail = Mail(from_email=from_email, to_emails=to_email, subject=subject)
        mail.add_content(Content("text/plain", plain_text_body))
        mail.add_content(Content("text/html", html_body))

        response = client.client.mail.send.post(request_body=mail.get())
        return int(response.status_code)
