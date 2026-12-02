from markupsafe import Markup, escape
from odoo import _, models

class ResGroups(models.Model):
    _inherit = "res.groups"

    def write(self, vals):
        if "users" not in vals:
            return super().write(vals)

        # Snapshot users on each group BEFORE write
        old_users_map = {group.id: group.users for group in self}
        res = super().write(vals)

        subtype_xmlid = "skr_user_access_chatter.mt_check_rights_messages"
        for group in self:
            old_users = old_users_map.get(group.id, self.env["res.users"])
            new_users = group.users

            added_users = new_users - old_users
            removed_users = old_users - new_users

            for user in added_users:
                body = Markup(
                    "<p><strong>%s</strong></p><ul>"
                    "<li><span style='color: #28a745;'>+ Added:</span> %s</li>"
                    "</ul>"
                ) % (_("Access Rights Updated:"), escape(group.full_name))
                user.sudo().message_post(
                    body=body,
                    subtype_xmlid=subtype_xmlid,
                    message_type="notification",
                )

            for user in removed_users:
                body = Markup(
                    "<p><strong>%s</strong></p><ul>"
                    "<li><span style='color: #dc3545;'>- Removed:</span> %s</li>"
                    "</ul>"
                ) % (_("Access Rights Updated:"), escape(group.full_name))
                user.sudo().message_post(
                    body=body,
                    subtype_xmlid=subtype_xmlid,
                    message_type="notification",
                )

        return res