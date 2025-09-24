from product import Product

from ListProduct import ListProduct

lp=ListProduct()
lp.addProduct(Product(100,'product 1',200,10))
lp.addProduct(Product(200,'product 2',200,15))
lp.addProduct(Product(300,'product 3',200,8))
lp.addProduct(Product(400,'product 4',200,20))
lp.addProduct(Product(500,'product 5',200,17))
print('List of Products:')
lp.printProduct()
lp.desc_sort_products_2()
print('List of Products sorted by descending order:')
lp.printProduct()