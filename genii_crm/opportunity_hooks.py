# Copyright (c) 2026, Genii Engineering and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import getdate, today, add_days


def validate(doc, method=None):
	# Calculate days_in_stage if stage_entry_date exists
	if doc.get("sales_stage"):
		stage_entry = frappe.db.get_value(
			"Opportunity",
			doc.name,
			"modified"
		)
		if stage_entry:
			# Use a custom hidden field or fall back to modified
			# For MVP, we use a simple calculation based on modified vs now
			# In production, store stage_entry_date on stage change
			doc.days_in_stage = get_days_since(doc.modified or today())

	# Auto-set probability based on stage
	stage_probability = {
		"Prospecting": 10,
		"Qualification": 25,
		"Proposal/Quotation": 50,
		"Negotiation": 75,
		"Closed Won": 100,
		"Closed Lost": 0
	}
	if doc.sales_stage in stage_probability and not doc.probability:
		doc.probability = stage_probability[doc.sales_stage]

	# Ensure deal_value maps to opportunity_amount
	if doc.deal_value and not doc.opportunity_amount:
		doc.opportunity_amount = doc.deal_value


def on_update(doc, method=None):
	# Track stage changes for days_in_stage
	old_stage = frappe.db.get_value("Opportunity", doc.name, "sales_stage")
	if old_stage and old_stage != doc.sales_stage:
		# Reset days in stage on stage change
		frappe.db.set_value("Opportunity", doc.name, "days_in_stage", 0)
		# On close (won), auto-create Customer and Project
		if doc.sales_stage == "Closed Won":
			create_customer_and_project(doc)


def create_customer_and_project(doc):
	# Create or link Customer
	customer = None
	if doc.party_name:
		# Check if lead exists and has a linked customer
		lead = frappe.get_doc("Lead", doc.party_name)
		if lead and lead.customer:
			customer = lead.customer
		else:
			# Create customer from lead/opportunity
			customer = frappe.get_doc({
				"doctype": "Customer",
				"customer_name": doc.customer_name or doc.title,
				"customer_type": "Individual",
				"territory": doc.territory,
				"sales_person": doc.sales_person,
				"original_lead": doc.party_name,
				"original_opportunity": doc.name
			}).insert(ignore_permissions=True)
			customer = customer.name

			# Update lead with customer link
			frappe.db.set_value("Lead", doc.party_name, "customer", customer)

	# Create Project linked to opportunity
	if customer:
		project = frappe.get_doc({
			"doctype": "Project",
			"project_name": f"{doc.title or doc.name} - Project",
			"customer": customer,
			"linked_opportunity": doc.name,
			"linked_campaign": doc.marketing_campaign,
			"sales_person": doc.sales_person,
			"territory": doc.territory
		}).insert(ignore_permissions=True)

		frappe.msgprint(
			f"Created Customer <b>{customer}</b> and Project <b>{project.name}</b>",
			alert=True,
			indicator="green"
		)


@frappe.whitelist()
def create_communication_log(opportunity, lead, values):
	values = frappe.parse_json(values)
	log = frappe.get_doc({
		"doctype": "Communication Log Entry",
		"communication_type": values.get("communication_type"),
		"communication_date": frappe.utils.now(),
		"outcome": values.get("outcome"),
		"duration": values.get("duration"),
		"notes": values.get("notes"),
		"opportunity": opportunity,
		"lead": lead,
		"created_by": frappe.session.user
	})
	log.insert(ignore_permissions=True)
	return log.name


def get_days_since(date_str):
	from frappe.utils import date_diff
	return date_diff(today(), getdate(date_str)) if date_str else 0
