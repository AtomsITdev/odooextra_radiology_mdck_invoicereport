from odoo import models


class AccountMove(models.Model):
    _inherit = "account.move"

    def _get_name_invoice_report(self):
        self.ensure_one()
        if self.move_type in ("out_invoice", "out_refund", "out_receipt"):
            return "odooextra_radiology_mdck_invoicereport.report_invoice_document"
        return super()._get_name_invoice_report()

    def _get_patient_report_identifier(self):
        self.ensure_one()
        partner = self.partner_id
        if "patient_number" in partner._fields and partner.patient_number:
            return partner.patient_number
        if partner.ref:
            return partner.ref
        return ""

    def _compute_payments_widget_reconciled_info(self):
        super()._compute_payments_widget_reconciled_info()
        payment_type_labels = {
            "cash": "Espèces",
            "bank": "Banque",
            "credit": "Carte",
            "sale": "Vente",
            "purchase": "Achat",
            "general": "Autre",
        }
        AccountPayment = self.env["account.payment"]

        for move in self:
            if not move.invoice_payments_widget:
                continue

            widget_vals = dict(move.invoice_payments_widget)
            content = widget_vals.get("content") or []
            for payment_vals in content:
                payment = AccountPayment.browse(payment_vals.get("account_payment_id")).exists()
                journal_type = payment.journal_id.type if payment else False
                payment_vals["payment_type_label"] = payment_type_labels.get(journal_type, "Autre")
            move.invoice_payments_widget = widget_vals
 