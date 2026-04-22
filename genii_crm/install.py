# Copyright (c) 2026, Genii Engineering and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def after_install():
	create_default_lead_score_config()
	frappe.msgprint(_("Genii CRM installed successfully. See SETUP.md for configuration steps."))


def create_default_lead_score_config():
	if not frappe.db.exists("Lead Score Config", {"is_default": 1}):
		config = frappe.get_doc({
			"doctype": "Lead Score Config",
			"config_name": "Default Scoring",
			"is_default": 1,
			"location_weight": 30,
			"lot_size_weight": 20,
			"zoning_weight": 20,
			"motivation_weight": 20,
			"budget_weight": 10
		})
		config.insert(ignore_permissions=True)
		frappe.db.commit()
