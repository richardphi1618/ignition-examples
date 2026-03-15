def onToolCalled(builder, udt_type_path, instance_path, overrides):
	# Extract the instance name from the instance_path
	instance_name = instance_path.rstrip("/").split("/")[-1]
	base_path = "/".join(instance_path.rstrip("/").split("/")[:-1])

	tag_config = {
		"name": instance_name,
		"tagType": "UdtInstance",
		"typeId": udt_type_path
	}

	# Merge any overrides (e.g. custom parameters, tag name overrides)
	if overrides:
		tag_config.update(overrides)

	result = system.tag.configure(
		basePath=base_path,
		tags=[tag_config],
		collisionPolicy="o"
	)

	return builder.text("Result: ", result)