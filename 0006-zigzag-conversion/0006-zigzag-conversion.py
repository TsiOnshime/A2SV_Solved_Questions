class Solution: 
	def convert(self, s: str, numRows: int) -> str:
		if numRows == 1:
			return s
		row_map ={row: "" for row in range(1, numRows+1)}
		
		row = 1
		up = True
		
		for letter in s: 
			row_map[row] += letter
			if (row == 1) or ((row < numRows) and up):
				row += 1
				up = True
			else:
				row -= 1
				up = False
				
		converted = ''
		for row in range(1,numRows+1):
			converted += row_map[row]
		return converted


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna