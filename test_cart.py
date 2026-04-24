import unittest
from cart import ShoppingCart


class TestCart(unittest.TestCase):
    def setUp(self):
        self.obj = ShoppingCart()

    def test_addItemWithNoQuantity(self):
        self.obj.add_item("Apple", 1.0)
        self.assertEqual(self.obj._items["Apple"]["quantity"], 1)

    def test_addItemWithQuantity(self):
        self.obj.add_item("Banana", 0.5, 3)
        self.assertEqual(self.obj._items["Banana"]["quantity"], 3)

    def test_addItemWithZeroQuantity(self):
        with self.assertRaises(ValueError):
            self.obj.add_item("Grapes", 2.0, 0)

    def test_addItemWithNegativeQuantity(self):
        with self.assertRaises(ValueError):
            self.obj.add_item("Mango", 1.5, -2)

    def test_addSameItem(self):
        self.obj.add_item("Apple", 1.0, 1)
        self.obj.add_item("Apple", 1.0, 1)
        self.assertEqual(self.obj._items["Apple"]["quantity"], 2)

    def test_addItemWithNegativePrice(self):
        with self.assertRaises(ValueError):
            self.obj.add_item("Orange", -1.0, 2)

    def test_WrongOrderOfParameters(self):
        with self.assertRaises(TypeError):
            self.obj.add_item(1.0, "Apple", 2)

    def test_removeExistingItem(self):
        self.obj.add_item("Peach", 1.0, 2)
        self.obj.remove_item("Peach")
        self.assertNotIn("Peach", self.obj._items)

    def test_removeNonExistingItem(self):
        with self.assertRaises(KeyError):
            self.obj.remove_item("NonExistingItem")

    def test_applyValidDiscountCode(self):
        self.obj.add_item("Item1", 20.0, 3)
        self.obj.apply_discount("SAVE20")
        self.assertEqual(self.obj._discount["type"], "percent")
        self.assertEqual(self.obj._discount["value"], 20)

    def test_applyInvalidDiscountCode(self):
        with self.assertRaises(ValueError):
            self.obj.apply_discount("INVALIDCODE")

    def test_applyDiscountCodeUnderRequirement(self):
        self.obj.add_item("Item2", 10.0, 2)
        with self.assertRaises(ValueError):
            self.obj.apply_discount("SAVE20")

    def test_applyDiscountOnBoundary(self):
        self.obj.add_item("Item3", 30.0, 1)
        self.obj.apply_discount("FLAT5")
        self.assertEqual(self.obj._discount["type"], "fixed")
        self.assertEqual(self.obj._discount["value"], 5.0)

    def test_applyDiscountJustUnderBoundary(self):
        self.obj.add_item("Item4", 29.99, 1)
        with self.assertRaises(ValueError):
            self.obj.apply_discount("FLAT5")

    def test_applyDiscountJustOverBoundary(self):
        self.obj.add_item("Item5", 30.01, 1)
        self.obj.apply_discount("FLAT5")
        self.assertEqual(self.obj._discount["type"], "fixed")
        self.assertEqual(self.obj._discount["value"], 5.0)

    def test_applyDiscountWithEmptyCart(self):
        with self.assertRaises(ValueError):
            self.obj.apply_discount("SAVE20")

    def test_getTotalWithPercentDiscount(self):
        self.obj.add_item("Item6", 50.0, 1)
        self.obj.apply_discount("SAVE10")
        total = self.obj.get_total()
        self.assertEqual(total, 45.0)

    def test_clearCart(self):
        self.obj.add_item("Item7", 10.0, 1)
        self.obj.clear()
        self.assertEqual(self.obj._items, {})
        self.assertIsNone(self.obj._discount)

    def test_getItemCount(self):
        self.obj.add_item("Item12", 5.0, 3)
        self.obj.add_item("Item13", 10.0, 2)
        count = self.obj.get_item_count()
        self.assertEqual(count, 5)

    def test_getItemCountWithEmptyCart(self):
        count = self.obj.get_item_count()
        self.assertEqual(count, 0)

    def test_getItemCountAfterClearingCart(self):
        self.obj.add_item("Item17", 5.0, 2)
        self.obj.clear()
        count = self.obj.get_item_count()
        self.assertEqual(count, 0)

    def test_subtotalCalculation(self):
        self.obj.add_item("Item18", 10.0, 2)
        self.obj.add_item("Item19", 5.0, 4)
        subtotal = self.obj._subtotal()
        self.assertEqual(subtotal, 40.0)


if __name__ == '__main__':
    unittest.main()
