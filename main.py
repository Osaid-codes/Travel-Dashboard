

""" This file is created just for testing purpose """
#
#
# from PIL import Image
#
# image = Image.open("./assets/min_we.jpg")
# image.save("./assets/working.png")
#
# image.show()
# print(image.size)
# print(image.format)
#
# # if len(given_amount) <= 0 or len(given_amount) <= 0 or len(curd) <= 0:
# #     CTkMessagebox(title="Missing Details",
# #                   message="Some of the data is missing right now, please recheck! ")
# # else:
# #     data = search_data, given_amount, from_opt_currency, to_opt_currency
# #
# #     with open(f"../history/recent_searches.json", "w", encoding="utf-8") as file:
# #         json.dump(data, file, ensure_ascii=False)

import datetime as dt

print(f"Saving Data in History")
x = dt.datetime.now()
date = x.strftime("%d %a %Y")
time = x.strftime("%I %M %S")

print([date , time])