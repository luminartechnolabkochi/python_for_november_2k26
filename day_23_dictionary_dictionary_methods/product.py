# product  id,title,brand,price

product = {"id":"sku123","title":"stripped shirt","brand":"pe","price":1300,"stock":2}

# add stock as 10 if stock is not exist else update stock as cur stock +10

if "stock" in product:

    product["stock"]+=10

else:

    product["stock"]=10

print(product)


# update offer as current offer + 100 if offer exist else add offer as 100

if "offer" in product:

    product["offer"]+=100

else:

    product["offer"]=100

print(product)