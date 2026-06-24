import json
import os.path
import datetime as dt
import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from api.weather import WeatherAPI
from api.country import CountryAPI
from api.currency import CurrencyAPI

class UiDashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Travel Assistance Dashboard")
        self.geometry("1000x1000")
        self.create_widgets()
        self._set_appearance_mode("light")
        self.configure(fg_color="#F4F6F8")

    def create_widgets(self):

        # ====================================================================== #
        #                                 LABELS                                 #
        # ====================================================================== #

        self.headline = ctk.CTkLabel(
            self, text="TRAVEL ASSISTANCE DASHBOARD",
            text_color="black",
            fg_color="#F4F6F8",
            font=("Bahnschrift", 34, "bold")
        )
        self.headline.grid(column=0, row=0, columnspan=3, padx=40, pady=25)

        self.amount_label = ctk.CTkLabel(
            self,
            text="Amount : ",
            font=("Bahnschrift", 30, "bold"),
            text_color="black",
            fg_color="#F4F6F8"
        )
        self.amount_label.grid(column=0, row=4, padx=53, pady=10, sticky="w")

        self.to_label = ctk.CTkLabel(
            self, text="To", fg_color="#F4F6F8",
            text_color="black", font=("Bahnschrift", 30, "bold")
        )
        self.to_label.grid(column=0, row=5, padx=123, pady=10)

        self.convert_label = ctk.CTkLabel(
            self, text="Converted Amount :", fg_color="#F4F6F8",
            text_color="black", font=("Bahnschrift", 30, "bold")
        )
        self.convert_label.grid(column=0, row=6, padx=53, pady=10, sticky="w")

        # ====================================================================== #
        #                                 ENTRIES                                #
        # ====================================================================== #

        self.search_entry = ctk.CTkEntry(
            self,
            width=650,
            height=40,
            font=("Segoe UI", 18),
            corner_radius=12,
            placeholder_text="Search Country",
            border_width=0,
            fg_color="white",
            text_color="black"
        )
        self.search_entry.grid(column=0, row=1, sticky="ew", padx=20, pady=20)
        print(f" search_entry : {self.search_entry.get()}")

        self.amount_entry = ctk.CTkEntry(
            self,
            width=600,
            height=40,
            placeholder_text="Enter Amount in Numbers",
            border_width=0,
            corner_radius=12,
            fg_color="white",
            text_color="black",
        )
        self.amount_entry.grid(column=0, row=4, columnspan=3, padx=200, pady=10)

        # ====================================================================== #
        #                                 BUTTONS                                #
        # ====================================================================== #

        self.search_button = ctk.CTkButton(
            self,
            text="🔍 Search",
            width=250,
            height=40,
            corner_radius=12,
            fg_color="#1F6AA5",
            hover_color="#144870",
            text_color="white",
            border_width=0,
            command=self.accessing_data
        )
        self.search_button.grid(column=1, row=1, padx=20, pady=20)

        self.convert_now = ctk.CTkButton(
            self,
            text="Convert",
            width=100,
            height=40,
            corner_radius=12,
            fg_color="#1F6AA5",
            hover_color="#144870",
            text_color="white",
            command=lambda :[self.currency_pipelines() , self.saved_recent_data()]
        )
        self.convert_now.grid(column=1,row=5,padx=30,pady=10,sticky="we")
        # ====================================================================== #
        #                                TEXTBOXES                               #
        # ====================================================================== #

        self.weather_box = ctk.CTkTextbox(
            self,
            width=900,
            height=200,
            corner_radius=12,
            fg_color="white",
            text_color="black",
            border_width=0,
            font=("Segoe UI", 14),

        )
        self.weather_box.grid(column=0, row=2, columnspan=3, padx=20, pady=10)

        self.country_details_box = ctk.CTkTextbox(
            self,
            width=900,
            height=200,
            corner_radius=12,
            fg_color="white",
            text_color="black",
            border_width=0,
            font=("Segoe UI", 14),

        )
        self.country_details_box.grid(column=0, row=3, columnspan=3, padx=20, pady=10)

        self.convert_text_box = ctk.CTkTextbox(
            self, width=400, height=40,
            fg_color="white", text_color="black",
            font=("Segoe UI", 25), corner_radius=12
        )
        self.convert_text_box.grid(column=0, row=6, columnspan=2, padx=225, pady=10, sticky="e")

        # ====================================================================== #
        #                              OPTION MENUS                              #
        # ====================================================================== #

        self.option_variable = ctk.StringVar(value="USD")
        self.from_currency = ctk.CTkOptionMenu(
            self,
            values=["USD", "EUR", "GBP", "JPY", "CNY", "INR", "CAD", "AUD", "CHF", "SGD"],
            variable=self.option_variable,

            width=150, height=40,
            corner_radius=12,

            font=("Segoe UI", 16, "bold"),
            dropdown_font=("Segoe UI", 14),

            fg_color="#FFFFFF",
            button_color="#1F6AA5",
            button_hover_color="#144870",

            text_color="#222222",

            dropdown_fg_color="#FFFFFF",
            dropdown_hover_color="#E8F1F8",
            dropdown_text_color="#222222"
        )
        self.from_currency.grid(column=0, row=5, padx=53, pady=10, sticky="w")

        self.to_currency_var = ctk.StringVar(value="INR")
        self.to_currency = ctk.CTkOptionMenu(
            self,
            values=["USD", "EUR", "GBP", "JPY", "CNY", "INR", "CAD", "AUD", "CHF", "SGD"],
            variable=self.to_currency_var,

            width=150, height=40,
            corner_radius=12,

            font=("Segoe UI", 16, "bold"),
            dropdown_font=("Segoe UI", 14),

            fg_color="#FFFFFF",
            button_color="#1F6AA5",
            button_hover_color="#144870",

            text_color="#222222",

            dropdown_fg_color="#FFFFFF",
            dropdown_hover_color="#E8F1F8",
            dropdown_text_color="#222222",

        )
        self.to_currency.grid(column=0, row=5, padx=(190,10), pady=10, sticky="e")

# -------------------------- Brain ------------------------------------ #

    def accessing_data(self):
        global wds,cds
        search_name = self.search_entry.get()

        print(f"Search Name sent to Weather and Country Api")

        weatherdata = WeatherAPI(search_name)
        countrydata = CountryAPI(search_name)

        wds = weatherdata.key_elements
        cds = countrydata.key_country_elements

        self.appending_data()
        return search_name

    def appending_data(self):
        self.weather_box.delete(1.0 , "end")
        self.weather_box.insert("end" ,wds )

        self.country_details_box.delete(1.0,"end")
        self.country_details_box.insert("end" , cds)

    def currency_pipelines(self):
        global curd

        given_amount = self.amount_entry.get()
        from_opt_currency = self.option_variable.get()
        to_opt_currency = self.to_currency_var.get()

        currency_data = CurrencyAPI(given_amount,from_opt_currency,to_opt_currency)
        curd = currency_data.key_element

        self.convert_text_box.delete("1.0" , "end")
        self.convert_text_box.insert("end" , curd)

    def saved_recent_data(self):

        print(f"Saving Data in History")

        x = dt.datetime.now()
        date = x.strftime("%d %a %Y")
        time = x.strftime("%I %M %S")

        search_data = self.search_entry.get()
        input_amount = self.amount_entry.get()
        from_curr = self.option_variable.get()
        to_curr = self.to_currency_var.get()

        if len(search_data) <= 0 or len(input_amount) <= 0 or len(curd) <= 0:
            CTkMessagebox(title="Missing Details",
                          message="Some of the data is missing right now, please recheck! ")
        else:

            data = {
                "Country" : search_data,
                "Amount" : input_amount,
                "From" : from_curr,
                "To" : to_curr,
                "Output" : curd,
                "Date" : date,
                "Time" : time
            }

            file_path = "../history/recent_searches.json"

            if os.path.exists(file_path) and os.path.getsize(file_path) > 0 :
                with open(file_path,"r",encoding="utf-8") as file :
                    existing_file = json.load(file)

                if not isinstance(existing_file,list) :
                    existing_file = []

            else:
                existing_file = []
            existing_file.append(data)

            with open(file_path,"w" ,encoding="utf-8") as file :
                json.dump(existing_file,file,ensure_ascii=False,indent=4)

        print(f"Data saved completely")

app = UiDashboard()
app.mainloop()