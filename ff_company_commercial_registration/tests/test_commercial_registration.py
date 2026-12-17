from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install")
class TestCommercialRegistration(TransactionCase):

    def test_native_identifier_and_pos_data(self):
        company = self.env.company
        original_vat = company.vat
        company.ff_commercial_registration_number = "1010123456"
        self.assertEqual(company.partner_id._get_additional_identifier("SA_CRN"), "1010123456")
        self.assertEqual(company.vat, original_vat)
        self.assertIn("ff_commercial_registration_number", company._load_pos_data_fields(None))
        company.partner_id._set_additional_identifier("SA_CRN", "1010123457")
        company.invalidate_recordset(["ff_commercial_registration_number"])
        self.assertEqual(company.ff_commercial_registration_number, "1010123457")
        company.ff_commercial_registration_number = False
        self.assertFalse(company.partner_id._get_additional_identifier("SA_CRN"))
