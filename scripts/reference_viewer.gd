extends Control
## Source-only reference viewer. Temporary links, separate layer preview.

const State = preload("res://scripts/reference_state.gd")
var state = State.new()
var views: Dictionary = {}
var assets: Dictionary = {}
var textures: Dictionary = {}
var title_label: Label
var status_label: Label
var description_label: Label
var scene_image: TextureRect
var layer_image: TextureRect
var layer_label: Label
var controls: HBoxContainer
var layer_panel: VBoxContainer
var filter_button: Button
var column: VBoxContainer

func _read_json(path: String) -> Dictionary:
	if not FileAccess.file_exists(path):
		return {}
	var parsed = JSON.parse_string(FileAccess.get_file_as_string(path))
	return parsed if parsed is Dictionary else {}

func _ready() -> void:
	_build_ui()
	var pilot := _read_json("res://content/pilot.json")
	var manifest := _read_json("res://assets/manifest.json")
	for view in pilot.get("views", []):
		views[view["id"]] = view
	for asset in manifest.get("assets", []):
		assets[asset["id"]] = asset
	if not views.has(pilot.get("start", "")):
		status_label.text = "Invalid or missing pilot manifest."
		return
	_show_view(pilot["start"])

func _build_ui() -> void:
	var margin := MarginContainer.new()
	add_child(margin)
	margin.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	for edge in ["left", "right", "top", "bottom"]:
		margin.add_theme_constant_override("margin_" + edge, 18)
	column = VBoxContainer.new()
	column.add_theme_constant_override("separation", 8)
	margin.add_child(column)
	var header := Label.new()
	header.text = "WAKE13   /   FOUNDATION-000   /   REFERENCE VIEWER"
	header.add_theme_font_size_override("font_size", 18)
	column.add_child(header)
	title_label = Label.new()
	title_label.add_theme_font_size_override("font_size", 28)
	column.add_child(title_label)
	description_label = Label.new()
	description_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	column.add_child(description_label)
	var display := HBoxContainer.new()
	display.size_flags_vertical = Control.SIZE_EXPAND_FILL
	display.add_theme_constant_override("separation", 12)
	column.add_child(display)
	scene_image = _image_view()
	display.add_child(scene_image)
	layer_panel = VBoxContainer.new()
	layer_panel.custom_minimum_size.x = 320
	display.add_child(layer_panel)
	layer_label = Label.new()
	layer_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	layer_panel.add_child(layer_label)
	var matte := ColorRect.new()
	matte.color = Color(0.30, 0.35, 0.38)
	matte.custom_minimum_size.y = 240
	matte.size_flags_vertical = Control.SIZE_EXPAND_FILL
	layer_panel.add_child(matte)
	layer_image = _image_view()
	matte.add_child(layer_image)
	layer_image.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	filter_button = Button.new()
	filter_button.text = "Switch optical layer"
	filter_button.pressed.connect(_switch_filter)
	layer_panel.add_child(filter_button)
	status_label = Label.new()
	status_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	column.add_child(status_label)
	controls = HBoxContainer.new()
	column.add_child(controls)
	var foot := Label.new()
	foot.text = "Temporary navigation • source art only • no physical route or production puzzle claimed"
	foot.add_theme_font_size_override("font_size", 13)
	column.add_child(foot)
	layer_panel.hide()

func _image_view() -> TextureRect:
	var image := TextureRect.new()
	image.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	image.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	image.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	image.size_flags_vertical = Control.SIZE_EXPAND_FILL
	image.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return image

func _texture(id: String) -> Texture2D:
	if textures.has(id):
		return textures[id]
	if not assets.has(id):
		return null
	var path: String = "res://" + assets[id]["local"]
	if ResourceLoader.exists(path):
		var imported = ResourceLoader.load(path)
		if imported is Texture2D:
			textures[id] = imported
			return imported
	if FileAccess.file_exists(path):
		var raw := Image.load_from_file(path)
		if raw != null and not raw.is_empty():
			var texture := ImageTexture.create_from_image(raw)
			textures[id] = texture
			return texture
	return null

func _show_view(id: String) -> void:
	if not views.has(id):
		return
	state.view_id = id
	var view: Dictionary = views[id]
	title_label.text = view["title"]
	description_label.text = view["description"]
	scene_image.texture = _texture(view["asset"])
	status_label.text = "Concept plate loaded; temporary view link only." if scene_image.texture != null else "Missing local plate. Run python tools/assets.py, then reimport or restart."
	for child in controls.get_children():
		controls.remove_child(child)
		child.queue_free()
	for exit in view.get("exits", []):
		var button := Button.new()
		button.text = exit["label"]
		button.pressed.connect(_show_view.bind(exit["to"]))
		controls.add_child(button)
	var show_optics := id == "cartographer"
	layer_panel.visible = show_optics
	if show_optics:
		_update_filter()

func _switch_filter() -> void:
	state.switch_filter()
	_update_filter()

func _update_filter() -> void:
	layer_image.texture = _texture(state.optical_state)
	var name := "Amber" if state.optical_state == "filter_amber" else "Smoke"
	layer_label.text = name + " optical layer / independent preview"
	if layer_image.texture == null:
		layer_label.text += " (missing local asset)"
