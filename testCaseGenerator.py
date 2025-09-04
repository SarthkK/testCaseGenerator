from solver import solve

# Read string from file
with open("cases.txt", "r") as f:
    content = f.read()

# Convert test cases to object
import ast
testCases = ast.literal_eval(content)

with open("hidden_test_cases.md", "w") as out:
    out.write(f"## Hidden Test Cases\n")

    for i in range(len(testCases)):
        out.write("\n")
        out.write(f"### Test case {i + 1}\n")
        out.write(f"**Input**\n")
        out.write("```\n")

        # get input for driver code
        out.write(f"{len(testCases[i])}\n")
        for j in testCases[i]:
            out.write(f"{j} ")
        out.write("\n")
        
        out.write("```\n")
        out.write(f"**Expected Output**\n")
        out.write("```\n")

        # get output for current test case
        ans = solve(testCases[i])

        out.write(str(ans) + "\n")
        
        out.write("```\n\n")
        out.write("---\n")
