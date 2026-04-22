app_name = "genii_crm"
app_title = "Genii CRM"
app_publisher = "Genii Engineering"
app_description = "Custom CRM Module for Homegenii / Genii Holdings"
app_email = "engineering@geniinow.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_js = "/assets/genii_crm/js/genii_crm.js"

# include js, css files in header of web template
# web_include_css = "/assets/genii_crm/css/genii_crm.css"
# web_include_js = "/assets/genii_crm/js/genii_crm.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "genii_crm/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"Doctype": "public/js/doctype.js"}
# webform_include_css = {"Doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
	"Lead": "public/js/lead.js",
	"Opportunity": "public/js/opportunity.js"
}

# Scheduled Tasks
# ---------------

scheduler_events = {
	"daily": [
		"genii_crm.utils.flag_at_risk_opportunities"
	]
}

# Document Events
# ---------------

doc_events = {
	"Lead": {
		"before_insert": "genii_crm.lead_hooks.before_insert",
		"after_insert": "genii_crm.lead_hooks.after_insert",
		"validate": "genii_crm.lead_hooks.validate"
	},
	"Opportunity": {
		"validate": "genii_crm.opportunity_hooks.validate",
		"on_update": "genii_crm.opportunity_hooks.on_update"
	}
}

# Fixtures
# --------

fixtures = [
	{
		"dt": "Custom Field",
		"filters": [
			[
				"name",
				"in",
				[
					"Lead-lead_score",
					"Lead-source_campaign",
					"Lead-county",
					"Lead-property_url",
					"Lead-acreage",
					"Lead-zoning",
					"Lead-motivation_level",
					"Opportunity-deal_value",
					"Opportunity-days_in_stage",
					"Opportunity-commission_rule",
					"Opportunity-marketing_campaign",
					"Opportunity-at_risk",
					"Opportunity-next_follow_up_date",
					"Customer-original_lead",
					"Customer-original_opportunity",
					"Project-linked_opportunity",
					"Project-linked_campaign"
				]
			]
		]
	},
	{
		"dt": "Property Setter",
		"filters": [
			[
				"name",
				"in",
				[
					"Lead-county-default",
					"Opportunity-days_in_stage-default"
				]
			]
		]
	}
]

# Installation
# ------------

after_install = "genii_crm.install.after_install"

# Testing
# -------

# before_tests = "genii_crm.install.before_tests"

# Overriding Methods
# ------------------

# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "genii_crm.event.get_events"
# }

# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "genii_crm.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting data
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------

# before_request = ["genii_crm.utils.before_request"]
# after_request = ["genii_crm.utils.after_request"]

# Job Events
# ----------
# before_job = ["genii_crm.utils.before_job"]
# after_job = ["genii_crm.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"genii_crm.auth.validate"
# ]

# Automatically update python controller files every time a document is saved.
# This is only applicable if the doctype controller file is not manually edited.
# auto_update_python_controller_files = True
