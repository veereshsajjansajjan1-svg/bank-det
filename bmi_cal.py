import sys

# Jenkins passes parameters as command-line arguments
# Format:
# python bmi_calculator_param.py <weight> <height>

weight = float(sys.argv[1])
height = float(sys.argv[2])

bmi = weight / (height * height)

print("Weight (kg):", weight)
print("Height (m):", height)
print("Calculated BMI:", bmi)
