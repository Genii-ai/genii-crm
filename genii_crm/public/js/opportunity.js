/* global frappe */

frappe.ui.form.on("Opportunity", {
	refresh: function (frm) {
		// Add quick call log button
		frm.add_custom_button(__("Log Call"), function () {
			genii_crm.show_quick_call_log(frm);
		}, __("Actions"));

		// Color-code card if in Kanban view context
		genii_crm.color_opportunity_card(frm);
	},

	sales_stage: function (frm) {
		// Reset stage entry date on stage change
		frm.set_value("days_in_stage", 0);
	}
});

frappe.provide("genii_crm");

genii_crm.show_quick_call_log = function (frm) {
	const d = new frappe.ui.Dialog({
		title: __("Quick Call Log"),
		fields: [
			{
				fieldname: "communication_type",
				fieldtype: "Select",
				label: __("Type"),
				options: "Call\nEmail\nMeeting\nNote",
				default: "Call",
				reqd: 1
			},
			{
				fieldname: "outcome",
				fieldtype: "Select",
				label: __("Outcome"),
				options: "\nNo Answer\nLeft Voicemail\nSpoke\nCall Back Later\nWrong Number",
				depends_on: "eval:doc.communication_type=='Call'"
			},
			{
				fieldname: "duration",
				fieldtype: "Int",
				label: __("Duration (min)")
			},
			{
				fieldname: "notes",
				fieldtype: "Text",
				label: __("Notes"),
				reqd: 1
			}
		],
		primary_action_label: __("Save Log"),
		primary_action: function (values) {
			frappe.call({
				method: "genii_crm.opportunity_hooks.create_communication_log",
				args: {
					opportunity: frm.doc.name,
					lead: frm.doc.party_name || "",
					values: values
				},
				callback: function (r) {
					if (!r.exc) {
						frappe.show_alert({ message: __("Communication logged"), indicator: "green" });
						frm.reload_doc();
						d.hide();
					}
				}
			});
		}
	});
	d.show();
};

genii_crm.color_opportunity_card = function (frm) {
	// This is a placeholder for any opportunity-specific card coloring
	// The main Kanban enhancement lives in genii_crm.js
};
