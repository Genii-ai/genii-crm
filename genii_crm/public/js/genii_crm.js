/* global frappe */

frappe.provide("genii_crm");

// Kanban board enhancements: color-coded deal cards by staleness
// green < 3 days, yellow 3-7, red > 7 since last contact

frappe.after_ajax(function () {
	if (frappe.router.current_route && frappe.router.current_route[0] === "List" && frappe.router.current_route[1] === "Opportunity") {
		genii_crm.enhance_kanban_cards();
	}
});

$(document).on("page-change", function () {
	if (frappe.router.current_route && frappe.router.current_route[0] === "List" && frappe.router.current_route[1] === "Opportunity") {
		setTimeout(genii_crm.enhance_kanban_cards, 1200);
	}
});

genii_crm.enhance_kanban_cards = function () {
	const cards = document.querySelectorAll(".kanban-card");
	if (!cards.length) return;

	cards.forEach(function (card) {
		const titleEl = card.querySelector(".kanban-card-title");
		if (!titleEl) return;
		const opportunity_name = titleEl.textContent.trim();
		if (!opportunity_name) return;

		frappe.db.get_value("Opportunity", opportunity_name, ["next_follow_up_date", "modified"])
			.then((r) => {
				if (!r.message) return;
				const today = frappe.datetime.get_today();
				const last_contact = r.message.next_follow_up_date || r.message.modified;
				const days = frappe.datetime.get_diff(today, last_contact);

				let color_class = "";
				if (days < 3) {
					color_class = "genii-card-green";
				} else if (days <= 7) {
					color_class = "genii-card-yellow";
				} else {
					color_class = "genii-card-red";
				}
				card.classList.add(color_class);
			});
	});
};

// Add CSS for card colors
const style = document.createElement("style");
style.textContent = `
	.genii-card-green { border-left: 4px solid #28a745 !important; }
	.genii-card-yellow { border-left: 4px solid #ffc107 !important; }
	.genii-card-red { border-left: 4px solid #dc3545 !important; }
`;
document.head.appendChild(style);
