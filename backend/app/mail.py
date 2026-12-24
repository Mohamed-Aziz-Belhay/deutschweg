import logging

import httpx

from .config import BREVO_API_KEY, MAIL_FROM, SHOW_RESET_LINK

log = logging.getLogger("uvicorn.error")


def send_reset(to: str, link: str) -> None:
    if not (BREVO_API_KEY and MAIL_FROM):
        if SHOW_RESET_LINK:
            log.warning("Password reset link for %s: %s", to, link)
        else:
            log.warning("Password reset requested but e-mail is not configured")
        return
    body = (f"Bonjour,\n\nPour choisir un nouveau mot de passe DeutschWeg (lien valable 30 minutes) :\n{link}\n\n"
            f"Si vous n'avez rien demandé, ignorez ce message.\n\nTo reset your password, open the link above.")
    try:
        httpx.post("https://api.brevo.com/v3/smtp/email", headers={"api-key": BREVO_API_KEY}, timeout=15,
                   json={"sender": {"email": MAIL_FROM, "name": "DeutschWeg"}, "to": [{"email": to}],
                         "subject": "Nouveau mot de passe / Password reset", "textContent": body}).raise_for_status()
    except httpx.HTTPStatusError as e:
        hint = " (BREVO_API_KEY must be an API key starting with xkeysib-, not an SMTP key)" if BREVO_API_KEY.startswith("xsmtpsib-") else ""
        log.warning("Reset e-mail refused by Brevo: HTTP %s%s", e.response.status_code, hint)
    except httpx.HTTPError as e:
        log.warning("Reset e-mail failed: %s", type(e).__name__)
