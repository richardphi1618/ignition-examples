def onToolCalled(builder):
	tagList = []
	def browse(path):
		results = system.tag.browse(path, {})
		for tag in results.getResults():
			fullPath = str(tag["fullPath"])
			tagType = str(tag["tagType"])
			if tagType == "Folder" or tagType == "Provider":
				browse(fullPath)
			else:
				tagList.append(fullPath)
	browse("[default]")
	return builder.text(str(tagList))