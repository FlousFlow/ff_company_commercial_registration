# Commercial Registration

Adds a direct Commercial Registration Number field to the company settings form.
The field uses Odoo's Saudi `SA_CRN` partner identifier. It prints on the standard POS receipt header and invoice PDF report.

Install alongside Saudi localization, Accounting, Point of Sale and Flous Flow POS Fast Entry. The receipt layout extends its company header. Enter the number under Settings → Companies. Existing generated PDF attachments are retained. Other custom report templates may need their own integration.

Saudi localization allows one Saudi additional identifier per partner. If a different Saudi identifier is already set, Odoo will reject the change. Review the existing identifier before replacing it.

## Compatibility

Requires Flous Flow POS Fast Entry **20.0.0.9.91** or a compatible newer version. Its receipt header and branch fields are inherited by this addon. Install the Fast Entry addon and its dependencies before installing this addon.
