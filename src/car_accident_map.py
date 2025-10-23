import pandas as pd
import folium
import matplotlib.pyplot as plt
import pathlib

file_pass = pathlib.Path(__file__).parent.parent / 'data'

output_dir = pathlib.Path(__file__).parent.parent / 'output'
output_dir.mkdir(parents=True, exist_ok=True)

html_dir = output_dir / 'html'
html_dir.mkdir(parents=True, exist_ok=True)

plt.rcParams['font.family'] = 'Yu Gothic'

df = pd.read_excel(file_pass / 'accident_data_dummy.xlsx')

df['時間'] = df['時間'].astype(str).str.extract(r'(\d{1,2}:\d{2})')[0]
df['時間'] = pd.to_datetime(df['時間'], format='%H:%M',errors='coerce').dt.strftime('%H:%M')
df['事故発生日'] = pd.to_datetime(df['事故発生日'],format='%Y-%m-%d', errors='coerce').dt.strftime('%Y-%m-%d')


df_data = df[['緯度','経度','事故発生日','時間','内容','自車損傷部','ドライバーコード']]

m = folium.Map([32.74231088923764, 130.97998596286763], zoom_start=8)

for lat,lon,day,time,content,part,dr_code in df_data.itertuples(index=False) :
    popup_text = f"""
        <div style="width:250px;">
            <b>内容：</b>{content}<br>
            <b>損傷部：</b>{part}<br>
            <b>ドライバー：</b>{dr_code}<br>
        </div>
        """
    folium.Marker([lat,lon],
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=f"{day} {time}"
        ).add_to(m)
        
m.save(html_dir / 'accident_data.html')

