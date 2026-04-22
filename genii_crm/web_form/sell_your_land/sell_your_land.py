import frappe

def get_context(context):
	# called by the web form controller
	pass


def onload(doc, method):
	# Set source campaign
	doc.source = "Website - Sell Your Land Form"
