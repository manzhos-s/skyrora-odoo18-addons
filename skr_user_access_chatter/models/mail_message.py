from odoo import _, models
from odoo.exceptions import UserError


class MailMessage(models.Model):
    _inherit = "mail.message"

    def _check_audit_log_protection(self):
        audit_subtype = self.env.ref(
            "skr_user_access_chatter.mt_check_rights_messages",
            raise_if_not_found=False,
        )
        if audit_subtype and any(msg.subtype_id == audit_subtype for msg in self):
            raise UserError(_("Access rights audit log messages cannot be modified or deleted."))

    def write(self, vals):
        self._check_audit_log_protection()
        return super().write(vals)

    def unlink(self):
        self._check_audit_log_protection()
        return super().unlink()