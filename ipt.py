import requests
import ipaddress

import os
import subprocess
import time

def clear():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)
    time.sleep(0.7)
while True:
    try:
        
        print("""
        ┳┏┓┏┳┓  ┏┻┓┏┓┏┻┓
        ┃┃┃ ┃ ━━┗━┓┣ ┗━┓
        ┻┣┛ ┻   ┗┳┛┗┛┗┳┛        
        """)
        ip = input("\033[96m" + """
        IP Query:
        _-------_
        $-> """ + "\033[0m")
        
        try:
            ipaddress.ip_address(ip)
            print("Valid")
            valid = True
        except ValueError:
            print("Invalid IP")
            time.sleep(0.6)
            clear()
            continue
        
        if ip == "":
            print("Error or empty try again!")
            clear()
            continue
        else:
            print("Wait 3 seconds just cause i want (:, remove it in code if you want to skip:")
            print("---------              ------------")
            for i in range(3, -1, -1):
                print(i, end="\r")
                time.sleep(1)
            time.sleep(0.5)
            subprocess.run("cls" if os.name == "nt" else "clear", shell=True)
            break
            
        if valid == False:
            print("Error: IP validation failed!")
            clear()
            continue
        elif valid == True:
            print("OK - [+]")
        else:
            print("Error")
    except KeyboardInterrupt:
        print("Close: KeyboardInterrupt [+]")
        quit()
            
url = f"http://ip-api.com/json/{ip}"

params = {
    "fields":
        "status,message,continent,continentCode,country,countryCode,region,regionName,city,district,zip,lat,lon,timezone,offset,currency,isp,org,as,reverse,mobile,proxy,hosting,query"
}

response = requests.get(url, params=params)
data = response.json()

if data["status"] == "success":
    print("Country: ", data["country"])
    print("Continent: ", data["continent"])
    print("ContinentCode: ", data["continentCode"])
    print("CountryCode: ", data["countryCode"])
    print("Region: ", data["region"])
    print("RegionName: ", data["regionName"])
    print("City: ", data["city"])
    print("District: ", data["district"])
    print("Zip: ", data["zip"])
    print("Lat: ", data["lat"])
    print("Lon: ", data["lon"])
    print("Timezone: ", data["timezone"])
    print("Offset: ", data["offset"])
    print("Currency: ", data["currency"])
    print("Isp: ", data["isp"])
    print("Org: ", data["org"])
    print("AS: ", data["as"])
    print("Reverse: ", data["reverse"])
    print("Mobile: ", data["mobile"])
    print("Proxy: ", data["proxy"])
    print("Hosting: ", data["hosting"])
    print("-----------------------_")
    print("Results on: ", data["query"])
    input("Press Anything To Close")    
else:
    print("Error", data.get("message"))
    input("Press Anything To Close")
    
    