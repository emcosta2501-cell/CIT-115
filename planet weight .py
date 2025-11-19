# Create a dictionary to hold the surface gravity factors for each planet relative to Earth's gravity
# Source for values: Chegg
GRAVITY_FACTORS = {
    "Mercury": 
    "Venus": 
    "Earth":   # Earth's gravity is the baseline
    "Moon": 
    "Mars": 
    "Jupiter": 
    "Saturn": 
    "Uranus": 
    "Neptune": 
    "Pluto": 
}

def calculate_planetary_weights():
    """
    Calculates and displays a person's weight on different planets.
    """
    try:
        # Prompt the user for their weight on Earth
        earth_weight = float(input("Please enter your weight on Earth (lbs): "))

        # Display the header
        print("\n--- Your Weight on Other Worlds ---")

        # Loop through the dictionary to calculate and print the weight for each planet
        for planet, factor in GRAVITY_FACTORS.items():
            # Calculate the weight on the current planet
            planetary_weight = earth_weight * factor
            
            # Print the result, formatted to two decimal places
            print(f"On {planet}: {planetary_weight:,.2f} lbs")

    except ValueError:
        # Handle cases where the user enters non-numeric input
        print("Invalid input. Please enter a numerical value for your weight.")

# Run the function
if __name__ == "__main__":
    calculate_planetary_weights(65.3)
