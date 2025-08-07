def distance_bw_points(n):
    point1 = []
    point2 = []
    total = 0

    print("\nEnter coordinates of Point 1:")
    for i in range(n):
        coordinate = float(input(f"Coordinate {i+1}: "))
        point1.append(coordinate)

    print("\nEnter coordinates of Point 2:")
    for i in range(n):
        coordinate = float(input(f"Coordinate {i+1}: "))
        point2.append(coordinate)

    for i in range(n):
        total += (point2[i] - point1[i])**2

    return total**0.5


print("                   Distance Between Points                  ")
print("------------------------------------------------------------")
print("\n1. Distance between 2 points in 2D")
print("2. Distance between 2 points in 3D")
print("3. Distance between 2 points in N dimensions")

choice = int(input("\nEnter your choice (1-3): "))

if choice == 1:
    dist = distance_bw_points(2)
    print(f"\nDistance in 2D: {dist:.4f}")
elif choice == 2:
    dist = distance_bw_points(3)
    print(f"\nDistance in 3D: {dist:.4f}")
elif choice == 3:
    n = int(input("\nEnter number of dimensions: "))
    dist = distance_bw_points(n)
    print(f"\nDistance in {n}D: {dist:.4f}")
else:
    print("Invalid choice. Please enter 1, 2, or 3.")
