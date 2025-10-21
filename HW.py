def mirrored_right_angle_triangle(height):
    for i in range(1, height + 1):
        spaces = height - i
        stars = i
        print(' ' * spaces + '*' * stars)

mirrored_right_angle_triangle(5)