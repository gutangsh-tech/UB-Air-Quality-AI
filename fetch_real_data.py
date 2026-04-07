import requests
import pandas as pd

def get_ub_data():
    # Шинэчлэгдсэн OpenAQ V3 хаяг (Улаанбаатар хотын байршлын ID: 6271)
    # Хэрэв энэ ID ажиллахгүй бол бид өөр хаяг туршина
    url = "https://api.openaq.org/v3/locations/6271/sensors"
    
    # sensors-оос PM2.5-ын sensor ID-г олох эсвэл шууд measurements ашиглах
    # Улаанбаатарын хувьд measurements хаяг нь илүү найдвартай:
    url_measurements = "https://api.openaq.org/v2/measurements"
    params = {
        "city": "Ulaanbaatar",
        "parameter": "pm25",
        "limit": 1000,
        "order_by": "datetime"
    }
    
    print("Бодит дата татаж байна, түр хүлээнэ үү...")
    # Тэмдэглэл: V2 заримдаа 410 өгч байгаа тул headers нэмж үзье
    headers = {"accept": "application/json"}
    response = requests.get(url_measurements, params=params, headers=headers)
    
    if response.status_code == 200:
        results = response.json().get('results', [])
        if not results:
            print("Дата олдсонгүй.")
            return

        data_list = []
        for r in results:
            data_list.append({
                'timestamp': r['date']['local'],
                'pm25_value': r['value']
            })
        
        df = pd.DataFrame(data_list)
        df.to_csv('real_ub_data.csv', index=False)
        print(f"Амжилттай! {len(df)} мөр бодит дата хадгалагдлаа.")
    else:
        print(f"Алдаа гарлаа: {response.status_code}")
        print("Хэрэв 410 алдаа гарсаар байвал OpenAQ түр засвартай байгаа гэсэн үг.")

if __name__ == "__main__":
    get_ub_data()