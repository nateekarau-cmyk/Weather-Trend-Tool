import pandas as pd
import matplotlib.pyplot as plt
import os

FILE_NAME = r"C:\Users\HomePC\Documents\NATE\USIU (University)\Year 1.2\Introduction to Programming (IST1025-D)\NATE KARAU (676687) - Project Work, IST1025-D\WeatherTrendTool\weather_data.csv"


# Create file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=[
            "Date", "Temperature", "Humidity", "Rainfall", "WindSpeed"
        ])
        df.to_csv(FILE_NAME, index=False)


# Add weather data
def add_weather_data():
    date = input("Enter Date (YYYY-MM-DD): ")
    temperature = float(input("Enter Temperature (°C): "))
    humidity = float(input("Enter Humidity (%): "))
    rainfall = float(input("Enter Rainfall (mm): "))
    windspeed = float(input("Enter Wind Speed (km/h): "))

    new_data = pd.DataFrame({
        "Date": [date],
        "Temperature": [temperature],
        "Humidity": [humidity],
        "Rainfall": [rainfall],
        "WindSpeed": [windspeed]
    })

    new_data.to_csv(FILE_NAME, mode='a', header=False, index=False)

    print("\nWeather data added successfully!\n")


# View weather data
def view_data():
    data = pd.read_csv(FILE_NAME)
    print("\nWeather Data:\n")
    print(data)


# Plot weather graphs
def plot_weather():
    data = pd.read_csv(FILE_NAME)

    # Temperature
    plt.figure()
    plt.plot(data["Date"], data["Temperature"], marker='o')
    plt.title("Temperature Trend")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45)

    # Humidity
    plt.figure()
    plt.plot(data["Date"], data["Humidity"], marker='o')
    plt.title("Humidity Trend")
    plt.xlabel("Date")
    plt.ylabel("Humidity (%)")
    plt.xticks(rotation=45)

    # Rainfall
    plt.figure()
    plt.plot(data["Date"], data["Rainfall"], marker='o')
    plt.title("Rainfall Trend")
    plt.xlabel("Date")
    plt.ylabel("Rainfall (mm)")
    plt.xticks(rotation=45)

    # Wind Speed
    plt.figure()
    plt.plot(data["Date"], data["WindSpeed"], marker='o')
    plt.title("Wind Speed Trend")
    plt.xlabel("Date")
    plt.ylabel("Wind Speed (km/h)")
    plt.xticks(rotation=45)

    plt.show()


# Calculate averages
def calculate_averages():
    data = pd.read_csv(FILE_NAME)

    print("\nWeather Averages:\n")

    print("Average Temperature:", data["Temperature"].mean())
    print("Average Humidity:", data["Humidity"].mean())
    print("Average Rainfall:", data["Rainfall"].mean())
    print("Average Wind Speed:", data["WindSpeed"].mean())


# Main Menu
def menu():
    while True:
        print("\nWeather Trend Plotting Tool")
        print("1. Add Weather Data")
        print("2. View Weather Data")
        print("3. Plot Weather Trends")
        print("4. Calculate Averages")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_weather_data()

        elif choice == "2":
            view_data()

        elif choice == "3":
            plot_weather()

        elif choice == "4":
            calculate_averages()

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice")


# Run program
create_file()
menu()