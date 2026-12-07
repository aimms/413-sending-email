# aimms How-to: Send an email from aimms

![aimms version](https://img.shields.io/badge/aimms-26.8-BCEC48?style=for-the-badge&labelColor=0B0B0C&color=BCEC48)
![Python version](https://img.shields.io/badge/Python-3.14-BCEC48?style=for-the-badge&labelColor=0B0B0C&color=BCEC48)

This repository contains the **minimal working example (MWE)** discussed in the following aimms How-to article:

**[Read the full article: Send an email from aimms](https://how-to.aimms.com/articles/413/413-sending-email-from-aimms.html)**

The aimms model fills a few string parameters (`sp_mailFrom`, `sp_mailTo`, `sp_mailSubject`,
`sp_mailBodyHtml`, `sp_mailAttachment`) and calls the Python function `send_email()` through the
Python-Bridge. That function sends the email with `smtplib` from the Python standard library and
reports the result in `sp_mailStatus`.

## Prerequisites

- aimms 26.8 or later, with the `pyaimms` repository library.
- [uv](https://docs.astral.sh/uv/), which aimms uses to set up the Python environment from `pyproject.toml`.
- An SMTP server you may send email through, for example the SMTP relay of an email service such as
  [Mailjet](https://www.mailjet.com/) (free plan available). With Mailjet, the user name and password are
  your API key and secret key, and you must verify your sender address first.

## Getting started

1. **Download:** download the project as a [.zip file](https://github.com/aimms/413-sending-email/archive/refs/heads/main.zip), or clone this repository.
2. **Credentials:** copy `envvars.example.bat` to `envvars.bat` and fill in your SMTP settings.
   `envvars.bat` is listed in `.gitignore`, so your password is never committed.
3. **Open:** run `envvars.bat`. It sets the environment variables and starts the aimms project from the same
   window, so aimms sees them. Alternatively, set `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER` and `SMTP_PASSWORD`
   as Windows user environment variables and start aimms as usual (restart aimms after changing them).
4. **Send:** set the sender and recipient in the procedure that sends the email, and run it.
5. **Explore:** open the **Model Explorer** (Ctrl+M) and the `PythonScripts` folder to examine the
   implementation described in the article.

## Project structure

```
AIMMS-project/413_sending_email/
├─ 413_sending_email.aimms
├─ pyproject.toml
├─ MainProject/
└─ PythonScripts/
   ├─ pyaimms_bridge.py   connection from Python to the aimms model
   └─ send_email.py       send_email(): builds and sends the email
```

## Support and feedback

This example is maintained by the **aimms User Support Team**.

- Questions? Reach out via the [aimms Community](https://community.aimms.com).

---

<sub>Maintained by the aimms User Support Team. We optimize the way you build optimization.</sub>
