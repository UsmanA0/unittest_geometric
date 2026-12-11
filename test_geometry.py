import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_from_radius(self):
        self.assertAlmostEqual(circle.area(3), 28.2743338823)

    def test_circumference_from_radius(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.8495559215)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimeter(0), 0)

    def test_fractional_radius(self):
        self.assertAlmostEqual(circle.area(0.5), 0.7853981634)
        self.assertAlmostEqual(circle.perimeter(0.5), 3.1415926536)

    def test_area_of_tiny_circle(self):
        self.assertTrue(math.isclose(circle.area(1e-10), 3.14159265359e-20))

    def test_circumference_of_tiny_circle(self):
        self.assertTrue(math.isclose(circle.perimeter(1e-10), 6.28318530718e-10))

    def test_area_of_large_circle(self):
        self.assertTrue(math.isclose(circle.area(1e100), 3.14159265359e200))

    def test_circumference_of_large_circle(self):
        self.assertTrue(math.isclose(circle.perimeter(1e100), 6.28318530718e100))

    def test_doubling_radius_quadruples_area(self):
        self.assertAlmostEqual(circle.area(7), 4 * circle.area(3.5))

    def test_doubling_radius_doubles_circumference(self):
        self.assertAlmostEqual(circle.perimeter(7), 2 * circle.perimeter(3.5))


class SquareTestCase(unittest.TestCase):
    def test_area_from_side(self):
        self.assertEqual(square.area(5), 25)

    def test_perimeter_from_side(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)

    def test_fractional_side(self):
        self.assertEqual(square.area(1.5), 2.25)
        self.assertEqual(square.perimeter(1.5), 6)

    def test_decimal_side(self):
        self.assertAlmostEqual(square.area(0.1), 0.01)
        self.assertAlmostEqual(square.perimeter(0.1), 0.4)

    def test_large_integer_area_is_exact(self):
        self.assertEqual(square.area(100_000_001), 10_000_000_200_000_001)

    def test_large_integer_perimeter_is_exact(self):
        self.assertEqual(square.perimeter(10**16 + 1), 40_000_000_000_000_004)

    def test_tripling_side_multiplies_area_by_nine(self):
        self.assertEqual(square.area(4.5), 9 * square.area(1.5))

    def test_tripling_side_triples_perimeter(self):
        self.assertEqual(square.perimeter(4.5), 3 * square.perimeter(1.5))

    def test_tiny_square(self):
        self.assertTrue(math.isclose(square.area(1e-10), 1e-20))
        self.assertTrue(math.isclose(square.perimeter(1e-10), 4e-10))


class RectangleTestCase(unittest.TestCase):
    def test_area_of_unequal_sides(self):
        self.assertEqual(rectangle.area(3, 5), 15)

    def test_perimeter_of_unequal_sides(self):
        self.assertEqual(rectangle.perimeter(3, 5), 16)

    def test_equal_sides(self):
        self.assertEqual(rectangle.area(10, 10), 100)
        self.assertEqual(rectangle.perimeter(10, 10), 40)

    def test_zero_width(self):
        self.assertEqual(rectangle.area(0, 10), 0)
        self.assertEqual(rectangle.perimeter(0, 10), 20)

    def test_zero_height(self):
        self.assertEqual(rectangle.area(10, 0), 0)
        self.assertEqual(rectangle.perimeter(10, 0), 20)

    def test_both_sides_zero(self):
        self.assertEqual(rectangle.area(0, 0), 0)
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_fractional_sides(self):
        self.assertEqual(rectangle.area(2.5, 1.5), 3.75)
        self.assertEqual(rectangle.perimeter(2.5, 1.5), 8)

    def test_swapping_sides(self):
        self.assertEqual(rectangle.area(2, 7), rectangle.area(7, 2))
        self.assertEqual(rectangle.perimeter(2, 7), rectangle.perimeter(7, 2))

    def test_long_thin_rectangle(self):
        self.assertEqual(rectangle.area(1024, 0.125), 128)
        self.assertEqual(rectangle.perimeter(1024, 0.125), 2048.25)

    def test_doubling_one_side_doubles_area(self):
        self.assertEqual(rectangle.area(6, 7), 2 * rectangle.area(3, 7))

    def test_extending_one_side_adds_twice_the_extension(self):
        self.assertEqual(rectangle.perimeter(3, 9) - rectangle.perimeter(3, 7), 4)

    def test_decimal_sides(self):
        self.assertAlmostEqual(rectangle.area(0.1, 0.2), 0.02)
        self.assertAlmostEqual(rectangle.perimeter(0.1, 0.2), 0.6)

    def test_large_integer_area_is_exact(self):
        self.assertEqual(rectangle.area(10**16 + 1, 3), 30_000_000_000_000_003)

    def test_large_integer_perimeter_is_exact(self):
        self.assertEqual(rectangle.perimeter(10**16 + 1, 2), 20_000_000_000_000_006)


class TriangleTestCase(unittest.TestCase):
    def test_odd_product_gives_half_unit_area(self):
        self.assertEqual(triangle.area(3, 5), 7.5)

    def test_scalene_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_fractional_base_and_height(self):
        self.assertEqual(triangle.area(1.5, 2.5), 1.875)

    def test_fractional_sides(self):
        self.assertEqual(triangle.perimeter(1.5, 2, 2.5), 6)

    def test_zero_base(self):
        self.assertEqual(triangle.area(0, 4), 0)

    def test_zero_height(self):
        self.assertEqual(triangle.area(4, 0), 0)

    def test_equilateral_triangle(self):
        self.assertEqual(triangle.perimeter(2.5, 2.5, 2.5), 7.5)

    def test_isosceles_triangle_with_short_base(self):
        self.assertEqual(triangle.perimeter(2, 2, 0.25), 4.25)

    def test_reordering_sides(self):
        for sides in [(5, 6, 8), (8, 5, 6), (6, 8, 5)]:
            with self.subTest(sides=sides):
                self.assertEqual(triangle.perimeter(*sides), 19)

    def test_one_side_equals_sum_of_others(self):
        for sides in [(5, 10, 15), (5, 15, 10), (15, 5, 10)]:
            with self.subTest(sides=sides):
                self.assertEqual(triangle.perimeter(*sides), 30)

    def test_zero_side_and_two_equal_sides(self):
        self.assertEqual(triangle.perimeter(0, 3, 3), 6)

    def test_three_zero_sides(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_zero_side_and_two_unequal_sides(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(0, 3, 4)

    def test_first_side_too_long(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(4, 1, 2)

    def test_second_side_too_long(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 4, 2)

    def test_third_side_too_long(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 4)

    def test_just_inside_triangle_inequality(self):
        longest = math.nextafter(5.0, 0.0)
        self.assertAlmostEqual(triangle.perimeter(2, 3, longest), 10.0)

    def test_just_outside_triangle_inequality(self):
        longest = math.nextafter(5.0, math.inf)
        with self.assertRaises(ValueError):
            triangle.perimeter(2, 3, longest)

    def test_large_integer_perimeter_is_exact(self):
        self.assertEqual(triangle.perimeter(10**16, 10**16, 1), 20_000_000_000_000_001)

    def test_integer_side_exceeds_limit_by_one(self):
        side = 10**16
        with self.assertRaises(ValueError):
            triangle.perimeter(side, side, 2 * side + 1)

    def test_short_base_and_long_height(self):
        self.assertAlmostEqual(triangle.area(1e-9, 1e9), 0.5)

    def test_doubling_height_doubles_area(self):
        self.assertEqual(triangle.area(3, 10), 2 * triangle.area(3, 5))


class InvalidLengthTestCase(unittest.TestCase):
    def check_each_argument(self, value, error):
        calls = [
            (circle.area, [3]), (circle.perimeter, [3]),
            (square.area, [3]), (square.perimeter, [3]),
            (rectangle.area, [3, 3]), (rectangle.perimeter, [3, 3]),
            (triangle.area, [3, 3]), (triangle.perimeter, [3, 3, 3]),
        ]
        for function, valid_args in calls:
            for index in range(len(valid_args)):
                args = valid_args.copy()
                args[index] = value
                with self.subTest(module=function.__module__, function=function.__name__, args=args):
                    with self.assertRaises(error):
                        function(*args)

    def test_negative_integer(self):
        self.check_each_argument(-1, ValueError)

    def test_negative_fraction(self):
        self.check_each_argument(-0.5, ValueError)

    def test_nan(self):
        self.check_each_argument(float("nan"), ValueError)

    def test_positive_infinity(self):
        self.check_each_argument(float("inf"), ValueError)

    def test_negative_infinity(self):
        self.check_each_argument(float("-inf"), ValueError)

    def test_numeric_string(self):
        self.check_each_argument("3", TypeError)

    def test_empty_string(self):
        self.check_each_argument("", TypeError)

    def test_missing_value(self):
        self.check_each_argument(None, TypeError)

    def test_true_is_not_a_length(self):
        self.check_each_argument(True, TypeError)

    def test_false_is_not_zero_length(self):
        self.check_each_argument(False, TypeError)

    def test_list_is_not_a_length(self):
        self.check_each_argument([], TypeError)

    def test_complex_number_is_not_a_length(self):
        self.check_each_argument(2 + 0j, TypeError)

    def test_zero_width_does_not_hide_invalid_height(self):
        with self.assertRaises(TypeError):
            rectangle.area(0, "3")

    def test_zero_height_does_not_hide_invalid_base(self):
        with self.assertRaises(ValueError):
            triangle.area(-2, 0)
