from markupsafe import Markup, escape
from odoo import _, models

class ResUsers(models.Model):
    _name = "res.users"
    _inherit = ["res.users", "mail.thread"]

    def write(self, vals):
        group_keys = [
            key for key in vals
            if key == "groups_id" or key.startswith(("sel_groups_", "in_group_"))
        ]

        if not group_keys:
            return super().write(vals)

        old_groups_map = {user.id: user.groups_id for user in self}
        res = super().write(vals)

        subtype_xmlid = "skr_user_access_chatter.mt_check_rights_messages"
        for user in self:
            old_groups = old_groups_map.get(user.id, self.env["res.groups"])
            new_groups = user.groups_id

            added_groups = new_groups - old_groups
            removed_groups = old_groups - new_groups

            if not added_groups and not removed_groups:
                continue

            body_parts = [Markup("<p><strong>%s</strong></p><ul>") % _("Access Rights Updated:")]

            for group in added_groups.sorted("full_name"):
                    body_parts.append(
                        Markup("<li><span style='color: #28a745;'>+ Added:</span> %s</li>")
                        % escape(group.full_name)
                    )

            for group in removed_groups.sorted("full_name"):
                    body_parts.append(
                        Markup("<li><span style='color: #dc3545;'>- Removed:</span> %s</li>")
                        % escape(group.full_name)
                    )

            body_parts.append(Markup("</ul>"))
            body = Markup("").join(body_parts)

            user.sudo().message_post(
                    body=body,
                    subtype_xmlid=subtype_xmlid,
                    message_type="notification",
                    )

        return res