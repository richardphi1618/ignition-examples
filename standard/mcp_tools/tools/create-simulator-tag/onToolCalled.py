def onToolCalled(builder, tag_config, tag_path):
	# Split tag_path into basePath and tag name
	parts = tag_path.rstrip("/").split("/")
	tag_name = parts[-1]
	base_path = "/".join(parts[:-1])

	# Ensure the tag config name matches the path
	tag_config["name"] = tag_name

	result = system.tag.configure(
		basePath=base_path,
		tags=[tag_config],
		collisionPolicy="o"
	)

	return builder.text("Result: ", result)