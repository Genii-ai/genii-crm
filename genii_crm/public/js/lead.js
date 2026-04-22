/* global frappe */

frappe.ui.form.on("Lead", {
	refresh: function (frm) {
		genii_crm.calculate_lead_score(frm);
	},

	address: function (frm) {
		genii_crm.extract_county_from_address(frm);
	},

	county: function (frm) {
		genii_crm.auto_assign_salesperson(frm);
	},

	acreage: function (frm) {
		genii_crm.calculate_lead_score(frm);
	},

	zoning: function (frm) {
		genii_crm.calculate_lead_score(frm);
	},

	motivation_level: function (frm) {
		genii_crm.calculate_lead_score(frm);
	},

	annual_revenue: function (frm) {
		genii_crm.calculate_lead_score(frm);
	}
});

frappe.provide("genii_crm");

genii_crm.extract_county_from_address = function (frm) {
	if (!frm.doc.address) return;

	// Try to extract county from the address text
	const address = frm.doc.address;

	// Common CA counties list for client-side extraction
	const ca_counties = [
		"Alameda", "Contra Costa", "Fresno", "Kern", "Kings", "Madera", "Marin",
		"Merced", "Napa", "San Benito", "San Francisco", "San Mateo", "Santa Clara",
		"Solano", "Sonoma", "Tulare"
	];

	let found = "";
	for (const county of ca_counties) {
		if (address.toLowerCase().includes(county.toLowerCase())) {
			found = county;
			break;
		}
	}

	if (found && frm.doc.county !== found) {
		frm.set_value("county", found);
	}
};

genii_crm.auto_assign_salesperson = function (frm) {
	if (!frm.doc.county || frm.doc.sales_person) return;

	frappe.db.get_value("County Mapping", { county: frm.doc.county, active: 1 }, ["territory", "sales_person"])
		.then((r) => {
			if (r.message) {
				frm.set_value("territory", r.message.territory);
				frm.set_value("sales_person", r.message.sales_person);
			}
		});
};

genii_crm.calculate_lead_score = function (frm) {
	frappe.call({
		method: "genii_crm.lead_hooks.calculate_lead_score",
		args: {
			lead: frm.doc
		},
		callback: function (r) {
			if (r.message != null) {
				frm.set_value("lead_score", r.message);
			}
		}
	});
};
