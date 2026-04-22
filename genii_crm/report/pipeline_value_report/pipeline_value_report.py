# Copyright (c) 2026, Genii Engineering and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.utils import get_first_day, get_last_day, today


def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data


def get_columns():
	return [
		{"label": _("Sales Person"), "fieldname": "sales_person", "fieldtype": "Link", "options": "Sales Person", "width": 150},
		{"label": _("Territory"), "fieldname": "territory", "fieldtype": "Link", "options": "Territory", "width": 150},
		{"label": _("Stage"), "fieldname": "stage", "fieldtype": "Data", "width": 150},
		{"label": _("Total Pipeline Value"), "fieldname": "total_pipeline_value", "fieldtype": "Currency", "width": 150},
		{"label": _("Weighted Forecast"), "fieldname": "weighted_forecast", "fieldtype": "Currency", "width": 150},
		{"label": _("Deals Count"), "fieldname": "deals_count", "fieldtype": "Int", "width": 120},
		{"label": _("Closing This Month"), "fieldname": "closing_this_month", "fieldtype": "Currency", "width": 150},
	]


def get_data(filters):
	conditions = get_conditions(filters)

	# Group by sales_person, territory, sales_stage
	results = frappe.db.sql(
		f"""
		SELECT
			sales_person,
			territory,
			sales_stage AS stage,
			SUM(opportunity_amount) AS total_pipeline_value,
			SUM(opportunity_amount * probability / 100) AS weighted_forecast,
			COUNT(name) AS deals_count,
			SUM(
				CASE
					WHEN expected_closing >= %(month_start)s AND expected_closing <= %(month_end)s
					THEN opportunity_amount
					ELSE 0
				END
			) AS closing_this_month
		FROM `tabOpportunity`
		WHERE docstatus < 2
		{conditions}
		GROUP BY sales_person, territory, sales_stage
		ORDER BY territory, sales_person, FIELD(sales_stage, 'Prospecting', 'Qualification', 'Proposal/Quotation', 'Negotiation', 'Closed Won', 'Closed Lost')
		""",
		{
			"month_start": get_first_day(today()),
			"month_end": get_last_day(today())
		},
		as_dict=True
	)

	# Add summary row
	if results:
		total_pipeline = sum(r.total_pipeline_value for r in results)
		total_weighted = sum(r.weighted_forecast for r in results)
		total_deals = sum(r.deals_count for r in results)
		total_closing = sum(r.closing_this_month for r in results)

		results.append({
			"sales_person": "",
			"territory": "",
			"stage": "<b>Total</b>",
			"total_pipeline_value": total_pipeline,
			"weighted_forecast": total_weighted,
			"deals_count": total_deals,
			"closing_this_month": total_closing
		})

	return results


def get_conditions(filters):
	conditions = ""
	if not filters:
		filters = {}

	if filters.get("sales_person"):
		conditions += f" AND sales_person = {frappe.db.escape(filters['sales_person'])}"
	if filters.get("territory"):
		conditions += f" AND territory = {frappe.db.escape(filters['territory'])}"
	if filters.get("sales_stage"):
		conditions += f" AND sales_stage = {frappe.db.escape(filters['sales_stage'])}"
	else:
		# By default exclude closed lost from pipeline view
		conditions += " AND sales_stage != 'Closed Lost'"

	return conditions
