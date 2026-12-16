import qrcode

img = qrcode.make('http://127.0.0.1:8000/')
img.save('images/food_ordering.png')
