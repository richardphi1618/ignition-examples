def onToolCalled(builder, tag_path, config):
	"""
	Updates configuration properties on an existing tag.

	tag_path: Full path to the tag to update, e.g. "[default]SimulatedTurbines/Turbine_01/Turbine Conditions/WIND_SPEED"
	config:   Dict of properties to update on the tag, e.g. {"opcItemPath": "[default]MySimulator/WIND_SPEED"}
	"""

	# Extract tag name and base path
	tag_name = tag_path.rstrip("/").split("/")[-1]
	base_path = "/".join(tag_path.rstrip("/").split("/")[:-1])

	# Build the config with the tag name included
	tag_config = {"name": tag_name}
	tag_config.update(config)

	result = system.tag.configure(
		basePath=base_path,
		tags=[tag_config],
		collisionPolicy="o"
	)

	return builder.text("Result: ", result)