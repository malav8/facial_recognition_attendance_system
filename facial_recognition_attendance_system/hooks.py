app_name = "facial_recognition_attendance_system"
app_title = "Facial Recognition Attendance System"
app_publisher = "malav@sanskatechnolab.com"
app_description = "Facial Recognition Attendance System"
app_email = "malav@sanskartechnolab.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "facial_recognition_attendance_system",
# 		"logo": "/assets/facial_recognition_attendance_system/logo.png",
# 		"title": "Facial Recognition Attendance System",
# 		"route": "/facial_recognition_attendance_system",
# 		"has_permission": "facial_recognition_attendance_system.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/facial_recognition_attendance_system/css/facial_recognition_attendance_system.css"
# app_include_js = "/assets/facial_recognition_attendance_system/js/facial_recognition_attendance_system.js"

# include js, css files in header of web template
# web_include_css = "/assets/facial_recognition_attendance_system/css/facial_recognition_attendance_system.css"
# web_include_js = "/assets/facial_recognition_attendance_system/js/facial_recognition_attendance_system.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "facial_recognition_attendance_system/public/scss/website"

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
# app_include_icons = "facial_recognition_attendance_system/public/icons.svg"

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

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "facial_recognition_attendance_system.utils.jinja_methods",
# 	"filters": "facial_recognition_attendance_system.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "facial_recognition_attendance_system.install.before_install"
# after_install = "facial_recognition_attendance_system.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "facial_recognition_attendance_system.uninstall.before_uninstall"
# after_uninstall = "facial_recognition_attendance_system.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "facial_recognition_attendance_system.utils.before_app_install"
# after_app_install = "facial_recognition_attendance_system.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "facial_recognition_attendance_system.utils.before_app_uninstall"
# after_app_uninstall = "facial_recognition_attendance_system.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "facial_recognition_attendance_system.notifications.get_notification_config"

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
# 		"facial_recognition_attendance_system.tasks.all"
# 	],
# 	"daily": [
# 		"facial_recognition_attendance_system.tasks.daily"
# 	],
# 	"hourly": [
# 		"facial_recognition_attendance_system.tasks.hourly"
# 	],
# 	"weekly": [
# 		"facial_recognition_attendance_system.tasks.weekly"
# 	],
# 	"monthly": [
# 		"facial_recognition_attendance_system.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "facial_recognition_attendance_system.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "facial_recognition_attendance_system.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "facial_recognition_attendance_system.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "facial_recognition_attendance_system.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["facial_recognition_attendance_system.utils.before_request"]
# after_request = ["facial_recognition_attendance_system.utils.after_request"]

# Job Events
# ----------
# before_job = ["facial_recognition_attendance_system.utils.before_job"]
# after_job = ["facial_recognition_attendance_system.utils.after_job"]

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
# 	"facial_recognition_attendance_system.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

