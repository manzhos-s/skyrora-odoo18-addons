{
    "name": "Chatter for User Access Rights",
    "version": "18.0.1.0.0",
    "category": "Administration",
    "summary": "Audit trail in User form chatter for all access rights changes",
    "description": """
        Adds a chatter section on the User Access Rights form to automatically log
        initial permissions and all subsequent access rights modifications with
        before/after values, protected from editing or deletion.
    """,
    "author": "Oleksandr Manzhos",
    "depends": ["base", "mail"],
    "data": [
        "data/mail_message_subtype_data.xml",
        "security/security.xml",
        "security/ir.model.access.csv",        
        "views/res_users_views.xml",
    ],
    "installable": True,
    "application": False,
    "license": "LGPL-3",
}