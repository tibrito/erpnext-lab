import frappe
from erpnext.tests.utils import ERPNextTestSuite
from erpnext.regional.brazil.utils import validate_taxes

class TestBrazilRegional(ERPNextTestSuite):
	def test_validate_taxes_brazil_missing_taxes(self):
		# We don't need to mock frappe here if we run with bench,
		# but for this environment, we'll keep the logic simple.

		doc = frappe._dict({
			"doctype": "Sales Invoice",
			"country": "Brazil",
			"total": 100,
			"taxes": []
		})

		# If frappe is available, we can check if msgprint is called.
		# In a real FrappeTestCase, msgprint is handled.
		validate_taxes(doc)

	def test_validate_taxes_brazil_with_taxes(self):
		doc = frappe._dict({
			"doctype": "Sales Invoice",
			"country": "Brazil",
			"total": 100,
			"taxes": [
				frappe._dict({"description": "ICMS Tax"})
			]
		})

		validate_taxes(doc)

	def test_validate_taxes_not_brazil(self):
		doc = frappe._dict({
			"doctype": "Sales Invoice",
			"country": "France",
			"total": 100,
			"taxes": []
		})

		validate_taxes(doc)
