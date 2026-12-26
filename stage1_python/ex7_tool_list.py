raw_tools = ["search", "calc", "search", "weather", "calc", "sql"]
unique_tools = []
for tool in raw_tools:
    if tool not in unique_tools:
       unique_tools.append(tool)
print("去重后数量：",len(unique_tools))
print("保序去重结果：",unique_tools)
print("集合快速去重：",set(raw_tools))