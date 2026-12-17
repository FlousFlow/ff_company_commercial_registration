from odoo import api, fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    ff_commercial_registration_number = fields.Char(
        string="Commercial Registration Number",
        compute="_compute_commercial_registration_number",
        inverse="_inverse_commercial_registration_number",
        help="Saudi commercial registration number stored in the company's additional identifiers.",
    )

    @api.depends("additional_identifiers")
    def _compute_commercial_registration_number(self):
        for company in self:
            company.ff_commercial_registration_number = (
                company.additional_identifiers or {}
            ).get("SA_CRN") or False

    def _inverse_commercial_registration_number(self):
        for company in self:
            company.partner_id._set_additional_identifier(
                "SA_CRN", company.ff_commercial_registration_number
            )

    @api.model
    def _load_pos_data_fields(self, config):
        return [*super()._load_pos_data_fields(config), "ff_commercial_registration_number"]
