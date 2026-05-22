import frappe
from frappe import _

def validate_taxes(doc, method=None):
	"""
	Placeholder for Brazilian tax validation (ICMS, PIS, COFINS).
	In a real scenario, this would check if the taxes are correctly calculated
	based on the Brazilian tax rules.
	"""
	if doc.country != "Brazil":
		return

	# Example: check for ICMS, PIS, or COFINS in taxes table
	tax_types = ["ICMS", "PIS", "COFINS"]
	found_taxes = []

	for tax in doc.taxes:
		for t in tax_types:
			if t in (tax.description or ""):
				found_taxes.append(t)

	if not found_taxes and doc.total > 0:
		# This is just a placeholder warning
		frappe.msgprint(_("Warning: No Brazilian specific taxes (ICMS, PIS, COFINS) found in the taxes table."))

def sales_invoice_validate(doc, method=None):
	validate_taxes(doc)

def purchase_invoice_validate(doc, method=None):
	validate_taxes(doc)
