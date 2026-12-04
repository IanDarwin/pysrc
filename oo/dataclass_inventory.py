# Example of a simple @dataclass

from dataclasses import dataclass

@dataclass
class InventoryItem:
	'''Class for keeping track of an item in inventory.'''
	name: str
	unit_price: float
	quantity_on_hand: int = 0
	def cost_on_hand(self) -> float:
		return self.unit_price * self.quantity_on_hand

w = InventoryItem("Widget", 12.50, 2)
print(w.cost_on_hand())
print( w == InventoryItem("Widget", 12.50, 2) )
print( repr(w) )
w.quantity_on_hand = 3
print( repr(w) )
