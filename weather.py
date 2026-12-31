from tkinter import *
from tkinter import messagebox as mb
from PIL import Image, ImageTk
import requests
from datetime import datetime

root = Tk()
root.title("Weather App")
root.geometry("900x800")

# Load and resize the image
img = Image.open('bg1.jpg')
img_photo = ImageTk.PhotoImage(img)

# Create and place the background label
bg_label = Label(root, image=img_photo)
bg_label.place(x=0, y=0, width=900, height=800)

def get_weather(): 
    global city
    city = city_input.get()
    api_key = ""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        kelvin = 273.15
        temp = data['main']['temp'] - kelvin
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind = (data['wind']['speed']) * 3.6
        epoch_time = data['dt']
        date_time = datetime.fromtimestamp(epoch_time)
        desc = data['weather'][0]['description']
        cloudy = data['clouds']['all']

        timelabel.config(text=str(date_time))
        temp_field.delete(0, END)
        temp_field.insert(0, '{:.2f}'.format(temp) + " Celsius")
        Pressure_field.delete(0, END)
        Pressure_field.insert(0, str(pressure) + " hPa")
        humid_field.delete(0, END)
        humid_field.insert(0, str(humidity) + "%")
        wind_field.delete(0, END)
        wind_field.insert(0, '{:.2f}'.format(wind) + " km/h")
        cloud_field.delete(0, END)
        cloud_field.insert(0, str(cloudy) + "%")
        desc_field.delete(0, END)
        desc_field.insert(0, str(desc))
    else:
        mb.showerror("Error", "City Not Found. Enter a valid city name")
        city_input.delete(0, END)

def reset():
    city_input.delete(0, END)
    temp_field.delete(0, END)
    Pressure_field.delete(0, END)
    humid_field.delete(0, END)
    wind_field.delete(0, END)
    cloud_field.delete(0, END)
    desc_field.delete(0, END)
    timelabel.config(text=" ")

def get_forecast():
    url1 = f'https://wttr.in/{city}.png'
    response1 = requests.get(url1)
    path = 'forecast_weather.png'
    if response1.status_code == 200:
        with open(path, 'wb') as f:
            f.write(response1.content)
        im = Image.open(path)
        im.show()

title = Label(root, text='Weather Detection and Forecast', fg='yellow', bg='royal blue', font=("Times New Roman", 25))
Label1 = Label(root, text='Enter the City name:', font=('bold', 12), bg='royal blue')
city_input = Entry(root, width=24, fg='red', font=12, relief=GROOVE)
timelabel = Label(root, text='', bg='royal blue', font=('bold', 14), fg='yellow')

btn_submit = Button(root, text='Get Weather', width=10, font=12, bg='lime green', command=get_weather)
btn_reset = Button(root, text='Reset', font=12, bg='lime green', command=reset)

label2 = Label(root, text="Temperature:", font=('bold', 12), bg='royal blue')
label3 = Label(root, text="Pressure:", font=('bold', 12), bg='royal blue')
label4 = Label(root, text="Humidity:", font=('bold', 12), bg='royal blue')
label5 = Label(root, text="Wind:", font=('bold', 12), bg='royal blue')
label6 = Label(root, text="Cloudiness:", font=('bold', 12), bg='royal blue')
label7 = Label(root, text="Description:", font=('bold', 12), bg='royal blue')

temp_field = Entry(root, width=24, font=11)
Pressure_field = Entry(root, width=24, font=11)
humid_field = Entry(root, width=24, font=11)
wind_field = Entry(root, width=24, font=11)
cloud_field = Entry(root, width=24, font=11)
desc_field = Entry(root, width=24, font=11)

title.place(x=220, y=50, height=50, width=470)
Label1.place(x=120, y=170, height=50, width=180)
timelabel.place(x=600, y=120, height=30, width=250)
btn_submit.place(x=350, y=260, height=50, width=170)

label2.place(x=120, y=350, height=40, width=120)
label3.place(x=120, y=400, height=40, width=120)
label4.place(x=120, y=450, height=40, width=120)
label5.place(x=120, y=500, height=40, width=120)
label6.place(x=120, y=550, height=40, width=120)
label7.place(x=120, y=600, height=40, width=120)

city_input.place(x=310, y=170, height=50, width=260)
temp_field.place(x=300, y=340, height=40, width=240)
Pressure_field.place(x=300, y=400, height=40, width=240)
humid_field.place(x=300, y=450, height=40, width=240)
wind_field.place(x=300, y=500, height=40, width=240)
cloud_field.place(x=300, y=550, height=40, width=240)
desc_field.place(x=300, y=600, height=40, width=240)
btn_reset.place(x=350, y=650, height=50, width=120)

root.mainloop()
