import math
while True:
    print("1 - Sum 2 numbers")
    print("2 - Subtract 2 numbers")
    print("3 - Multiply 2 numbers")
    print("4 - Divide 2 numbers")
    print("5 - Sum 3 numbers")
    print("6 - Subtract 3 numbers")
    print("7 - Multiply 3 numbers")
    print("8 - Calculate the area of a square")
    print("9 - Calculate the area of a triangle")
    print("10 - Calculate the area of a rectangle")
    print("11 - Calculate the area of a circle")
    print("12 - Calculate the area of a figure that have more than 4 sides")
    print("13 - Calculate the total area, volume or/and lateral area of a prism")
    print("14 - Calculate the total area, volume or/and lateral area of a pyramid")
    print("15 - Calculate the total area, volume or/and lateral area of a cylinder")
    print("16 - Calculate the total area, volume or/and lateral area of a cone")
    print("17 - Calculate the total area or/and volume of a sphere")
    print("18 - Go back to main menu")
    math_answer = int(input("Which one you want to know: "))
    if math_answer == 1:
        num1 = int(input("What is the first number? "))
        num2 = int(input("What is the second number? "))
        print("Sum =", num1 + num2)
    if math_answer == 2:
        num3 = int(input("What is the first number? "))
        num4 = int(input("What is the second number? "))
        print("Subtraction =", num3 - num4)
    if math_answer == 3:
        num5 = int(input("What is the first number? "))
        num6 = int(input("What is the second number? "))
        print("Multiplication =", num5 * num6)
    if math_answer == 4:
        num7 = int(input("What is the first number? "))
        num8 = int(input("What is the second number? "))
        print("Division =", num7 / num8)
    if math_answer == 5:
        num9 = int(input("What is the first number? "))
        num10 = int(input("What is the second number? "))
        num11 = int(input("What is the third number? "))
        print("Sum =", num10 + num11 + num9)
    if math_answer == 6:
        print("Remember the numbers will subtract like this: first number - (second number - third number)")
        num12 = int(input("What is the first number? "))
        num13 = int(input("What is the second number? "))
        num14 = int(input("What is the third number? "))
        print("Subtraction =", num12 - (num13 - num14))
    if math_answer == 7:
        num15 = int(input("What is the first number? "))
        num16 = int(input("What is the second number? "))
        num17 = int(input("What is the third number? "))
        print("Multiplication =", num15 * num16 * num17)
    if math_answer == 8:
        side_square = int(input("What is the length of one side? "))
        print("Area of the square =", side_square * side_square)
    if math_answer == 9:
        base_triangle = int(input("What is the length of the base? "))
        height_triangle = int(input("What is the height of the triangle? "))
        print("Area of the triangle =", (height_triangle * base_triangle) / 2)
    if math_answer == 10:
        side_rectangle = int(input("What is the length of one side? "))
        side_rectangle2 = int(input("What is the length of another side? "))
        print("Area of the rectangle =", (side_rectangle * side_rectangle2))
    if math_answer == 11:
        radius_circle = int(input("What is the length of the radius? "))
        num_pi = int(input("Put num pi (not all the digits): "))
        print("Area of the circle =", (radius_circle * radius_circle) * num_pi)
    if math_answer == 12:
        length_side = int(input("What is the length of one side? "))
        sides_of_figure = int(input("How many sides your figure have? "))
        ap = int(input("What is the length of the apothema of the base in your figure? "))
        perimeter_prism = length_side * sides_of_figure
        print(f"Area of the prism of {sides_of_figure} sides = ", (perimeter_prism * ap) / 2)
    if math_answer == 13:
        print("1 - Volume of the prism")
        print("2 - Lateral area of the prism")
        print("3 - Total area of the prism")
        prism_anw = int(input("Which one do you want to know? "))
        if prism_anw == 1:
            area_base_prism = int(input("What is the area of the base? "))
            height_prism = int(input("What is the height of the prism? "))
            print("The volume of the prism =", area_base_prism * height_prism)
        if prism_anw == 2:
            p_base_prism = int(input("What is the perimeter of the base of the prism? "))
            height_prism2 = int(input("What is the height of the prism? "))
            print("The lateral area of the prism =", p_base_prism * height_prism2)
        if prism_anw == 3:
            p_base_prism = int(input("What is the perimeter of the base of the prism? "))
            height_prism2 = int(input("What is the height of the prism? "))
            area_base_prism2 = int(input("What is the area of the base? "))
            al_prism = int(p_base_prism * height_prism2)
            print("The total area of the prism =", al_prism + (2 * p_base_prism))
    if math_answer == 14:
        print("1 - Volume of the pyramid")
        print("2 - Lateral area of the pyramid")
        print("3 - Total area of the pyramid")
        pyramid_anw = int(input("Which one do you want to know? "))
        if pyramid_anw == 1:
            base_pyramid = int(input("What is the area of the base? "))
            height_pyramid = int(input("What is the height of the pyramid? "))
            print("The volume of the pyramid =", (base_pyramid * height_pyramid) / height_pyramid)
        if pyramid_anw == 2:
            number_sides_pyramid = int(input("How many sides your pyramid has? "))
            height_pyramid = int(input("What is the height of the pyramid? "))
            base_pyramid = int(input("What is the area of the base? "))
            side_base_pyramid = int(input("What is the length of one side of the base? "))
            apothema_pyramid = math.sqrt((height_pyramid * height_pyramid + base_pyramid * base_pyramid))
            lateral_area_pyramid = apothema_pyramid * side_base_pyramid * number_sides_pyramid
            print("The lateral area of the pyramid =", lateral_area_pyramid)
        if pyramid_anw == 3:
            number_sides_pyramid = int(input("How many sides your pyramid has? "))
            height_pyramid = int(input("What is the height of the pyramid? "))
            side_base_pyramid = int(input("What is the length of one side of the base? "))
            base_pyramid = int(input("What is the area of the base? "))
            apothema_pyramid = math.sqrt((height_pyramid * height_pyramid + base_pyramid * base_pyramid))
            lateral_area_pyramid = apothema_pyramid * side_base_pyramid * number_sides_pyramid
            total_area_pyramid = lateral_area_pyramid + base_pyramid
            print("The total area of the pyramid =", total_area_pyramid)
    if math_answer == 15:
        print("1 - Volume of the cylinder")
        print("2 - Lateral area of the cylinder")
        print("3 - Total area of the cylinder")
        cylinder_anw = int(input("Which one do you want to know? "))
        if cylinder_anw == 1:
            height_cylinder = int(input("What is the height of the cylinder? "))
            radius_cylinder = int(input("What is the radius of the cylinder? "))
            num_pi = str(input("Put num pi (not all the digits): "))
            print("The volume of the cylinder =", (radius_cylinder * radius_cylinder) * height_cylinder * num_pi)
        if cylinder_anw == 2:
            radius_cylinder = int(input("What is the radius of the cylinder? "))
            num_pi = str(input("Put num pi (not all the digits): "))
            height_cylinder = int(input("What is the height of the cylinder? "))
            print("The lateral area of the cylinder =", 2 * num_pi * radius_cylinder * height_cylinder)
        if cylinder_anw == 3:
            radius_cylinder = int(input("What is the radius of the cylinder? "))
            num_pi = str(input("Put num pi (not all the digits): "))
            height_cylinder = int(input("What is the height of the cylinder? "))
            base_area_cylinder = int((radius_cylinder * radius_cylinder) * num_pi)
            lateral_area_cylinder = int(2 * num_pi * radius_cylinder * height_cylinder)
            print("The total area of the cylinder =", lateral_area_cylinder + (2 * base_area_cylinder))
    if math_answer == 16:
        print("1 - Volume of the cone")
        print("2 - Lateral area of the cone")
        print("3 - Total area of the cone")
        cone_anw = int(input("Which one do you want to know? "))
        if cone_anw == 1:
            height_cone = int(input("Which is the height of the cone? "))
            radius_cone = int(input("What is the radius of the cone? "))
            num_pi = str(input("Put num pi (not all the digits): "))
            base_area_cone = int((radius_cone * radius_cone) * num_pi)
            print("The cone volume is = ",  (height_cone * base_area_cone) / 2)
        if cone_anw == 2:
            radius_cone = int(input("What is the radius of the cone? "))
            num_pi = str(input("Put number pi (not all the digits): "))
            height_cone = int(input("What is the height of the cone? "))
            g = math.sqrt(((height_cone * height_cone) + (radius_cone * radius_cone)))
            lateral_area_cone = int(radius_cone * num_pi * g)
            print("The lateral area of the cone =", lateral_area_cone)
        if cone_anw == 3:
            radius_cone = int(input("What is the radius of the cone? "))
            num_pi = str(input("Put number pi (not all the digits): "))
            height_cone = int(input("What is the height of the cone? "))
            g2 = int((height_cone * height_cone) + (radius_cone * radius_cone))
            g = math.sqrt(g2)
            base_area_cone = int((radius_cone * radius_cone) * num_pi)
            lateral_area_cone = int(radius_cone * num_pi * g)
            print("The total area of the cone =", base_area_cone +  lateral_area_cone)
    if math_answer == 17:
        print("1 - Volume of the sphere")
        print("2 - Total area of the sphere")
        sphere_anw = int(input("Which one do you want to know? "))
        if sphere_anw == 1:
            num_pi = str(input("Put num pi (not all the digits): "))
            radius_sphere = int(input("What is the radius of the sphere? "))
            volume_sphere = int((num_pi * (radius_sphere * radius_sphere)))
            volume_sphere2 = int((4 * volume_sphere) / 3)
            print("The volume of the sphere =", volume_sphere2)
        if sphere_anw == 2:
            num_pi = str(input("Put num pi (not all the digits): "))
            radius_sphere = int(input("What is the radius of the sphere? "))
            total_area_sphere = int(num_pi * (radius_sphere * radius_sphere))
            total_area_sphere2 = int(4 * total_area_sphere)
            print("The total area of the sphere =", total_area_sphere2)
    if math_answer == 18:
        break