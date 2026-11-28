raw_data = ["pyTHon", " For ", "DUMMIES "]
wrangled_data = []

for word in raw_data:
	if len(word.strip()) > 3: 
		wrangled_data.append(word.lower().strip())

if not wrangled_data: # data didn't survive to the purge
	print("The items of the original list does not have more than 3 characters.")
else:
	print(f"Raw data: {raw_data}\nWrangled data: {wrangled_data}")