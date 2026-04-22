# Copyright (c) 2026, Genii Engineering and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class LeadScoreConfig(Document):
	def validate(self):
		total = (
			(self.location_weight or 0)
			+ (self.lot_size_weight or 0)
			+ (self.zoning_weight or 0)
			+ (self.motivation_weight or 0)
			+ (self.budget_weight or 0)
		)
		self.total_weight = total
		if total != 100:
			frappe.throw("Total weights must equal 100%")
