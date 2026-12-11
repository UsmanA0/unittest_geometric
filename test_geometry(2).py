import math
import unittest

import circle
import rectangle
import square
import triangle


NEGATIVE_LENGTHS = (-1, -0.5)
NON_FINITE_LENGTHS = (math.nan, math.inf, -math.inf)
INVALID_TYPES = ("3", "", None, True, False, [], 2 + 0j)


def check_invalid_lengths(test, function, valid_args, values, error):
    for value in values:
        for index in range(len(valid_args)):
            args = valid_args.copy()
            args[index] = value
            with test.subTest(args=args):
                test.assertRaises(error, function, *args)


class CircleAreaTestCase(unittest.TestCase):
    def test_area_from_radius(self):
        self.assertAlmostEqual(circle.area(3), 28.2743338823)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)

    def test_fractional_radius(self):
        self.assertAlmostEqual(circle.area(0.5), 0.7853981634)

    def test_tiny_circle(self):
        self.assertTrue(math.isclose(circle.area(1e-10), 3.14159265359e-20))

    def test_large_circle(self):
        self.assertTrue(math.isclose(circle.area(1e100), 3.14159265359e200))

    def test_doubling_radius_quadruples_area(self):
        self.assertAlmostEqual(circle.area(7), 4 * circle.area(3.5))

    def test_negative_radius(self):
        check_invalid_lengths(self, circle.area, [3], NEGATIVE_LENGTHS, ValueError)

    def test_non_finite_radius(self):
        check_invalid_lengths(self, circle.area, [3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_radius_type(self):
        check_invalid_lengths(self, circle.area, [3], INVALID_TYPES, TypeError)


class CirclePerimeterTestCase(unittest.TestCase):
    def test_circumference_from_radius(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.8495559215)

    def test_zero_radius(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_fractional_radius(self):
        self.assertAlmostEqual(circle.perimeter(0.5), 3.1415926536)

    def test_tiny_circle(self):
        self.assertTrue(math.isclose(circle.perimeter(1e-10), 6.28318530718e-10))

    def test_large_circle(self):
        self.assertTrue(math.isclose(circle.perimeter(1e100), 6.28318530718e100))

    def test_doubling_radius_doubles_circumference(self):
        self.assertAlmostEqual(circle.perimeter(7), 2 * circle.perimeter(3.5))

    def test_negative_radius(self):
        check_invalid_lengths(self, circle.perimeter, [3], NEGATIVE_LENGTHS, ValueError)

    def test_non_finite_radius(self):
        check_invalid_lengths(self, circle.perimeter, [3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_radius_type(self):
        check_invalid_lengths(self, circle.perimeter, [3], INVALID_TYPES, TypeError)


class SquareAreaTestCase(unittest.TestCase):
    def test_area_from_side(self):
        self.assertEqual(square.area(5), 25)

    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)

    def test_fractional_side(self):
        self.assertEqual(square.area(1.5), 2.25)
        self.assertAlmostEqual(square.area(0.1), 0.01)

    def test_large_integer_area_is_exact(self):
        self.assertEqual(square.area(100_000_001), 10_000_000_200_000_001)

    def test_tripling_side_multiplies_area_by_nine(self):
        self.assertEqual(square.area(4.5), 9 * square.area(1.5))

    def test_tiny_square(self):
        self.assertTrue(math.isclose(square.area(1e-10), 1e-20))

    def test_negative_side(self):
        check_invalid_lengths(self, square.area, [3], NEGATIVE_LENGTHS, ValueError)

    def test_non_finite_side(self):
        check_invalid_lengths(self, square.area, [3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_side_type(self):
        check_invalid_lengths(self, square.area, [3], INVALID_TYPES, TypeError)


class SquarePerimeterTestCase(unittest.TestCase):
    def test_perimeter_from_side(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_zero_side(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_fractional_side(self):
        self.assertEqual(square.perimeter(1.5), 6)
        self.assertAlmostEqual(square.perimeter(0.1), 0.4)

    def test_large_integer_perimeter_is_exact(self):
        self.assertEqual(square.perimeter(10**16 + 1), 40_000_000_000_000_004)

    def test_tripling_side_triples_perimeter(self):
        self.assertEqual(square.perimeter(4.5), 3 * square.perimeter(1.5))

    def test_tiny_square(self):
        self.assertTrue(math.isclose(square.perimeter(1e-10), 4e-10))

    def test_negative_side(self):
        check_invalid_lengths(self, square.perimeter, [3], NEGATIVE_LENGTHS, ValueError)

    def test_non_finite_side(self):
        check_invalid_lengths(self, square.perimeter, [3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_side_type(self):
        check_invalid_lengths(self, square.perimeter, [3], INVALID_TYPES, TypeError)


class RectangleAreaTestCase(unittest.TestCase):
    def test_area_of_unequal_sides_in_either_order(self):
        self.assertEqual(rectangle.area(3, 5), 15)
        self.assertEqual(rectangle.area(2, 7), 14)
        self.assertEqual(rectangle.area(7, 2), 14)

    def test_equal_sides(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_zero_sides(self):
        for sides in [(0, 10), (10, 0), (0, 0)]:
            with self.subTest(sides=sides):
                self.assertEqual(rectangle.area(*sides), 0)

    def test_fractional_sides(self):
        self.assertEqual(rectangle.area(2.5, 1.5), 3.75)
        self.assertEqual(rectangle.area(1024, 0.125), 128)
        self.assertAlmostEqual(rectangle.area(0.1, 0.2), 0.02)

    def test_doubling_one_side_doubles_area(self):
        self.assertEqual(rectangle.area(6, 7), 2 * rectangle.area(3, 7))

    def test_large_integer_area_is_exact(self):
        self.assertEqual(rectangle.area(10**16 + 1, 3), 30_000_000_000_000_003)

    def test_negative_sides(self):
        check_invalid_lengths(self, rectangle.area, [3, 3], NEGATIVE_LENGTHS, ValueError)

    def test_non_finite_sides(self):
        check_invalid_lengths(self, rectangle.area, [3, 3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_side_types(self):
        check_invalid_lengths(self, rectangle.area, [3, 3], INVALID_TYPES, TypeError)
        self.assertRaises(TypeError, rectangle.area, 0, "3")


class RectanglePerimeterTestCase(unittest.TestCase):
    def test_perimeter_of_unequal_sides_in_either_order(self):
        self.assertEqual(rectangle.perimeter(3, 5), 16)
        self.assertEqual(rectangle.perimeter(2, 7), 18)
        self.assertEqual(rectangle.perimeter(7, 2), 18)

    def test_equal_sides(self):
        self.assertEqual(rectangle.perimeter(10, 10), 40)

    def test_zero_sides(self):
        self.assertEqual(rectangle.perimeter(0, 10), 20)
        self.assertEqual(rectangle.perimeter(10, 0), 20)
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_fractional_sides(self):
        self.assertEqual(rectangle.perimeter(2.5, 1.5), 8)
        self.assertEqual(rectangle.perimeter(1024, 0.125), 2048.25)
        self.assertAlmostEqual(rectangle.perimeter(0.1, 0.2), 0.6)

    def test_extending_one_side_adds_twice_the_extension(self):
        self.assertEqual(rectangle.perimeter(3, 9) - rectangle.perimeter(3, 7), 4)

    def test_large_integer_perimeter_is_exact(self):
        self.assertEqual(rectangle.perimeter(10**16 + 1, 2), 20_000_000_000_000_006)

    def test_negative_sides(self):
        check_invalid_lengths(self, rectangle.perimeter, [3, 3], NEGATIVE_LENGTHS, ValueError)

    def test_non_finite_sides(self):
        check_invalid_lengths(self, rectangle.perimeter, [3, 3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_side_types(self):
        check_invalid_lengths(self, rectangle.perimeter, [3, 3], INVALID_TYPES, TypeError)


class TriangleAreaTestCase(unittest.TestCase):
    def test_odd_product_gives_half_unit_area(self):
        self.assertEqual(triangle.area(3, 5), 7.5)

    def test_fractional_base_and_height(self):
        self.assertEqual(triangle.area(1.5, 2.5), 1.875)

    def test_zero_base(self):
        self.assertEqual(triangle.area(0, 4), 0)

    def test_zero_height(self):
        self.assertEqual(triangle.area(4, 0), 0)

    def test_short_base_and_long_height(self):
        self.assertAlmostEqual(triangle.area(1e-9, 1e9), 0.5)

    def test_doubling_height_doubles_area(self):
        self.assertEqual(triangle.area(3, 10), 2 * triangle.area(3, 5))

    def test_negative_dimensions(self):
        check_invalid_lengths(self, triangle.area, [3, 3], NEGATIVE_LENGTHS, ValueError)
        self.assertRaises(ValueError, triangle.area, -2, 0)

    def test_non_finite_dimensions(self):
        check_invalid_lengths(self, triangle.area, [3, 3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_dimension_types(self):
        check_invalid_lengths(self, triangle.area, [3, 3], INVALID_TYPES, TypeError)


class TrianglePerimeterTestCase(unittest.TestCase):
    def test_valid_triangles(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)
        self.assertEqual(triangle.perimeter(1.5, 2, 2.5), 6)
        self.assertEqual(triangle.perimeter(2.5, 2.5, 2.5), 7.5)
        self.assertEqual(triangle.perimeter(2, 2, 0.25), 4.25)

    def test_reordering_sides(self):
        for sides in [(5, 6, 8), (8, 5, 6), (6, 8, 5)]:
            with self.subTest(sides=sides):
                self.assertEqual(triangle.perimeter(*sides), 19)

    def test_degenerate_triangles(self):
        for sides in [(5, 10, 15), (5, 15, 10), (15, 5, 10)]:
            with self.subTest(sides=sides):
                self.assertEqual(triangle.perimeter(*sides), 30)
        self.assertEqual(triangle.perimeter(0, 3, 3), 6)
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_impossible_triangles(self):
        for sides in [(4, 1, 2), (1, 4, 2), (1, 2, 4), (0, 3, 4)]:
            with self.subTest(sides=sides):
                self.assertRaises(ValueError, triangle.perimeter, *sides)

    def test_boundary_of_triangle_inequality(self):
        inside = math.nextafter(5.0, 0.0)
        outside = math.nextafter(5.0, math.inf)
        self.assertAlmostEqual(triangle.perimeter(2, 3, inside), 10.0)
        self.assertRaises(ValueError, triangle.perimeter, 2, 3, outside)

    def test_large_integer_sides_keep_precision(self):
        side = 10**16
        self.assertEqual(triangle.perimeter(side, side, 1), 20_000_000_000_000_001)
        self.assertRaises(ValueError, triangle.perimeter, side, side, 2 * side + 1)

    def test_negative_sides(self):
        check_invalid_lengths(self, triangle.perimeter, [3, 3, 3], NEGATIVE_LENGTHS, ValueError)

    def test_non_finite_sides(self):
        check_invalid_lengths(self, triangle.perimeter, [3, 3, 3], NON_FINITE_LENGTHS, ValueError)

    def test_invalid_side_types(self):
        check_invalid_lengths(self, triangle.perimeter, [3, 3, 3], INVALID_TYPES, TypeError)
