from odoo import models, fields

class ComplianceMaster(models.Model):
    _name = 'clinic.compliance.master'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Compliance Master'

    name = fields.Char(string='Name', required=True,tracking=True)
    active = fields.Boolean(string='Active', default=True,tracking=True)  # #211 Archive / Unarchive
    category = fields.Selection([
        ('safety', 'Safety'),
        ('medical', 'Medical'),
        ('legal', 'Legal'),
        ('environmental', 'Environmental'),
        ('other', 'Other'),
    ], string='Category', default='other',tracking=True)
    period_days = fields.Integer(string='Re-check Period (Days)',tracking=True)

    _sql_constraints = [
        (
            'unique_compliance_name',
            'UNIQUE(name)',
            'This Compliance Master already exists! Duplicate names are not allowed.'
        )
    ]