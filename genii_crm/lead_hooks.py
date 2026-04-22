# Copyright (c) 2026, Genii Engineering and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import getdate


def before_insert(doc, method=None):
	# Extract county from address before insert
	if doc.address and not doc.county:
		county = extract_county_from_address_text(doc.address)
		if county:
			doc.county = county


def after_insert(doc, method=None):
	# Auto-assign territory and salesperson based on county
	if doc.county:
		mapping = frappe.db.get_value(
			"County Mapping",
			{"county": doc.county, "active": 1},
			["territory", "sales_person"],
			as_dict=True
		)
		if mapping:
			if not doc.territory:
				frappe.db.set_value("Lead", doc.name, "territory", mapping.territory)
			if not doc.sales_person:
				frappe.db.set_value("Lead", doc.name, "sales_person", mapping.sales_person)


def validate(doc, method=None):
	# Ensure county is extracted if address changed
	if doc.address and not doc.county:
		county = extract_county_from_address_text(doc.address)
		if county:
			doc.county = county

	# Calculate lead score
	score = calculate_lead_score(doc)
	if score is not None:
		doc.lead_score = score


def extract_county_from_address_text(address):
	if not address:
		return None

	ca_counties = [
		"Alameda", "Contra Costa", "Fresno", "Kern", "Kings", "Madera", "Marin",
		"Merced", "Napa", "San Benito", "San Francisco", "San Mateo", "Santa Clara",
		"Solano", "Sonoma", "Tulare"
	]

	address_lower = address.lower()
	for county in ca_counties:
		if county.lower() in address_lower:
			return county
	return None


@frappe.whitelist()
def calculate_lead_score(lead):
	if isinstance(lead, str):
		lead = frappe.parse_json(lead)

	# Get default lead score config
	config = frappe.db.get_value(
		"Lead Score Config",
		{"is_default": 1},
		["location_weight", "lot_size_weight", "zoning_weight", "motivation_weight", "budget_weight"],
		as_dict=True
	)

	if not config:
		# Fallback equal weights
		config = frappe._dict({
			"location_weight": 20,
			"lot_size_weight": 20,
			"zoning_weight": 20,
			"motivation_weight": 20,
			"budget_weight": 20
		})

	score = 0

	# Location score: county present = full weight
	if lead.get("county"):
		score += config.location_weight

	# Lot size score: acreage > 0 = full weight
	if lead.get("acreage") and lead.get("acreage") > 0:
		score += config.lot_size_weight

	# Zoning score: zoning present = full weight
	if lead.get("zoning"):
		score += config.zoning_weight

	# Motivation score
	motivation = lead.get("motivation_level", "")
	if motivation == "Urgent":
		score += config.motivation_weight
	elif motivation == "High":
		score += config.motivation_weight * 0.75
	elif motivation == "Medium":
		score += config.motivation_weight * 0.5
	elif motivation == "Low":
		score += config.motivation_weight * 0.25

	# Budget score: annual_revenue or custom budget field present
	if lead.get("annual_revenue") and lead.get("annual_revenue") > 0:
		score += config.budget_weight

	return int(score)
