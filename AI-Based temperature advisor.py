print("===AI-BASED TEMPERATURE ADVISOR===")
temperature=float(input("Enter current temperature(°C): "))
if temperature<=0:
    advice="It’s cold–wear a jacket"
elif temperature <= 15:
    advice="It’s cool–wear a sweater"
elif temperature<= 25:
    advice="It’s warm–stay hydrated"
else:
    advice="It’s hot–stay indoors"
print("\n---Temperature Advice Result---")
print("Temperature:",temperature,"°C")
print("Advice:",advice)
print("\n---Second method Temperature Advice Result---")
print(f"Temperature:{temperature}°C")
print(f"Advice:{advice}")
print("\nThank you for using the AI-Based Temperature Advisor!")