import clr  # comes from pythonnet

# Add a reference to the .NET System assembly
clr.AddReference("System")

# Import .NET classes
from System import DateTime

# Use .NET DateTime
now = DateTime.Now

print("Hello from pythonnet!")
print(f"The current .NET DateTime is: {now}")
