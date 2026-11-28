raw_data = ["pyTHon", " For ", "DUMMIES "]
wrangled_data = []

for word in raw_data:
	cleaned = word.strip().lower()
	if len(cleaned) > 3: 
		wrangled_data.append(cleaned)

if not wrangled_data: # data didn't survive to the purge
	print("None of the items in the original list have more than 3 characters.")
else:
	print(f"Raw data: {raw_data}\nWrangled data: {wrangled_data}")
