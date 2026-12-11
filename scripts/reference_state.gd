extends RefCounted
## In-memory demonstration state; not a production simulation or save system.

var view_id: String = ""
var optical_state: String = "filter_amber"

func switch_filter() -> void:
	optical_state = "filter_smoke" if optical_state == "filter_amber" else "filter_amber"
