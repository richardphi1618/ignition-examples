def onToolCalled(builder, udt_path):
	"""
	Returns the full UDT definition for a given type path.
	Example udt_path: "[default]_types_/Apex Standards/Turbine"
	"""
	import json
	try:
		# Read the UDT type definition
		results = system.tag.getConfiguration(udt_path, recursive=True)
		
		if not results:
			return {"error": "UDT not found at path: " + udt_path}
		
		# Convert to a serializable structure
		def parseTagConfig(tag):
			config = {
				"name": str(tag.get("name", "")),
				"tagType": str(tag.get("tagType", "")),
				"dataType": str(tag.get("dataType", "")),
				"valueSource": str(tag.get("valueSource", "")),
				"engUnit": str(tag.get("engUnit", "")),
				"tooltip": str(tag.get("tooltip", "")),
			}
			# Include children if present (nested UDT members)
			children = tag.get("tags", [])
			if children:
				config["members"] = [parseTagConfig(c) for c in children]
			return config
		
		definition = parseTagConfig(results[0])
		return builder.text(json.dumps(definition, indent=2))

	except Exception as e:
		return builder.text({"error": str(e)})
