#  Question 1: Height
def height_calculation(h0, t):
    g=9.8 # Gravitational acceleration in m/s^2
    height=h0-0.5*g*t*t
    return round(height) # Round to one decimal

# Question 2: Speed
def calculate_cardistance(t):
    speed=20 # Car's constant speed in m/s
    distance= speed*t
    return distance


if __name__ == '__main__':
    initial_height=float(input("Enter your initial height in meters:"))
    calling_time=float(input("Enter the time:"))
    final_value=(height_calculation(initial_height, calling_time))  
    print(f"Height of the ball at time {calling_time} is {final_value},  meters")

    cartime=float(input("Enter time for car: "))
    total_distance=(calculate_cardistance(cartime))
    print(f"The car will travel for {total_distance} meters in {cartime} seconds.")