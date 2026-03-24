app_name = "erpnext_portugal"
app_title = "ERPNext Portugal"
app_publisher = "Envlab"
app_description = "Compliance with Portuguese legislation"
app_email = "support@envlab.tech"
app_license = "mit"

fixtures = [
	{
		"dt": "Custom Field",
		"filters": [["module", "in", ["ERPNext Portugal"]]],
	},
	{"dt": "Portugal Tax Exemption"},
	{"dt": "Portugal Tax Code"},
]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "erpnext_portugal",
# 		"logo": "/assets/erpnext_portugal/logo.png",
# 		"title": "ERPNext Portugal",
# 		"route": "/erpnext_portugal",
# 		"has_permission": "erpnext_portugal.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/erpnext_portugal/css/erpnext_portugal.css"
# app_include_js = "/assets/erpnext_portugal/js/erpnext_portugal.js"

# include js, css files in header of web template
# web_include_css = "/assets/erpnext_portugal/css/erpnext_portugal.css"
# web_include_js = "/assets/erpnext_portugal/js/erpnext_portugal.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "erpnext_portugal/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "erpnext_portugal/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "erpnext_portugal.utils.jinja_methods",
# 	"filters": "erpnext_portugal.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "erpnext_portugal.install.before_install"
# after_install = "erpnext_portugal.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "erpnext_portugal.uninstall.before_uninstall"
# after_uninstall = "erpnext_portugal.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "erpnext_portugal.utils.before_app_install"
# after_app_install = "erpnext_portugal.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "erpnext_portugal.utils.before_app_uninstall"
# after_app_uninstall = "erpnext_portugal.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "erpnext_portugal.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"erpnext_portugal.tasks.all"
# 	],
# 	"daily": [
# 		"erpnext_portugal.tasks.daily"
# 	],
# 	"hourly": [
# 		"erpnext_portugal.tasks.hourly"
# 	],
# 	"weekly": [
# 		"erpnext_portugal.tasks.weekly"
# 	],
# 	"monthly": [
# 		"erpnext_portugal.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "erpnext_portugal.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "erpnext_portugal.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "erpnext_portugal.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["erpnext_portugal.utils.before_request"]
# after_request = ["erpnext_portugal.utils.after_request"]

# Job Events
# ----------
# before_job = ["erpnext_portugal.utils.before_job"]
# after_job = ["erpnext_portugal.utils.after_job"]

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
# 	"erpnext_portugal.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
