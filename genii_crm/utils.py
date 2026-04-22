# Copyright (c) 2026, Genii Engineering and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import today, add_days, getdate


def flag_at_risk_opportunities():
	"""Daily scheduled job: flag opportunities as At Risk if no activity for 7 days."""
	seven_days_ago = add_days(today(), -7)

	# Find opportunities where next_follow_up_date is older than 7 days
	# or modified is older than 7 days and next_follow_up_date is not set
	opportunities = frappe.db.sql(
		"""
		SELECT name FROM `tabOpportunity`
		WHERE sales_stage NOT IN ('Closed Won', 'Closed Lost')
		AND (
			(next_follow_up_date IS NOT NULL AND next_follow_up_date < %(date)s)
			OR
			(next_follow_up_date IS NULL AND modified < %(datetime)s)
		)
		AND (at_risk = 0 OR at_risk IS NULL)
		""",
		{"date": seven_days_ago, "datetime": seven_days_ago + " 00:00:00"},
		as_dict=True
	)

	count = 0
	for opp in opportunities:
		frappe.db.set_value("Opportunity", opp.name, "at_risk", 1)
		count += 1

	frappe.db.commit()

	if count > 0:
		frappe.log_error(
			title="Genii CRM: At-Risk Opportunities Flagged",
			message=f"Flagged {count} opportunities as At Risk due to no activity for 7+ days."
		)

	return count
