import pandas as pd
import openpyxl
from openpyxl.drawing.image import Image
import matplotlib.pyplot as plt
import pathlib

output_dir = pathlib.Path(__file__).parent.parent/ 'output'
output_dir.mkdir(parents=True, exist_ok=True)

file_pass = pathlib.Path(__file__).parent.parent / 'data'


images_dir = output_dir / 'images'
excel_dir = output_dir / 'excel'


for d in [images_dir, excel_dir]:
    d.mkdir(parents=True, exist_ok=True)



plt.rcParams['font.family'] = 'Yu Gothic'

df = pd.read_excel(file_pass / 'accident_data_dummy.xlsx')
df['事故発生日'] = pd.to_datetime(df['事故発生日'])

img_file = []

#事故発生月推移
monthly = df['事故発生日'].dt.strftime('%Y-%m').value_counts().reset_index().sort_values(by='事故発生日',ascending=True)
monthly.columns = ['事故発生月','件数']

#事故発生月推移グラフ
ax4 = monthly.plot.line(x='事故発生月', y='件数',figsize=(10, 6), marker='o',markersize=8)
ax4.set_xlabel('事故発生月')
ax4.set_ylabel('件数')
ax4.set_title('○○期 事故発生月推移')
plt.xticks(rotation=0, ha='center')
plt.tight_layout()
file4 = images_dir / 'graf4.png'
plt.savefig(file4)
plt.close()
img_file.append(file4)

#事故場所
accident_place = df['住所'].value_counts().reset_index()
accident_place.columns = ['事故発生場所','回数']


#事故場所グラフ
ax1 = accident_place.plot.bar(x='事故発生場所', y='回数',color='green',figsize=(10, 6))
ax1.set_xlabel('場所')
ax1.set_ylabel('事故件数')
ax1.set_title('県ごとの事故件数')

plt.xticks(rotation=0, ha='center')

for i, v in enumerate(accident_place['回数']):
    ax1.text(i, v + 0.1, str(v), ha='center', va='bottom')

plt.tight_layout()
file1 = images_dir / 'graf1.png'
plt.savefig(file1)
plt.close()
img_file.append(file1)

#ドライバー事故件数（２件以上）
accident_dr = df['ドライバーコード'].value_counts().reset_index()
accident_dr.columns = ['ドライバーコード','事故数']
accident_dr_twice = accident_dr[accident_dr['事故数'] >=2]

#ドライバー事故件数（２件以上）
ax2 = accident_dr_twice.plot.bar(x='ドライバーコード',y='事故数',color='red',figsize=(12, 6))
ax2.set_xlabel('ドライバーコード')
ax2.set_ylabel('事故数')
ax2.set_title('ドライバー事故数（２回以上）')
plt.xticks(rotation=0, ha='center')

for i, v in enumerate(accident_dr_twice['事故数']):
    ax2.text(i, v + 0.1, str(v), ha='center', va='bottom')

plt.tight_layout()
file2 = images_dir / 'graf2.png'
plt.savefig(file2)
plt.close()
img_file.append(file2)

#車破損場所TOP5
accident_part = df['自車損傷部'].value_counts().reset_index()
accident_part.columns = ['自車損傷部','回数']
accident_part_top_five = accident_part.sort_values(by='回数',ascending=False).head(5)

#車破損場所TOP5グラフ
ax3 = accident_part_top_five.plot.bar(x='自車損傷部',y='回数',figsize=(9, 6))
ax3.set_xlabel('損傷部')
ax3.set_ylabel('回数')
ax3.set_title('車両損傷部 TOP5')
plt.xticks(rotation=0, ha='center')

for i, v in enumerate(accident_part_top_five['回数']):
    ax3.text(i, v + 0.1, str(v), ha='center', va='bottom')

plt.tight_layout()
file3 = images_dir / 'graf3.png'
plt.savefig(file3)
plt.close()
img_file.append(file3)

book = openpyxl.Workbook()

for i, img_file in enumerate(img_file):
    if i ==0:
        sheet = book.active
        sheet.title = f'グラフ{i+1}'
    else:
        sheet = book.create_sheet(title=f'グラフ{i+1}')
    img = Image(img_file)   
    sheet.add_image(img,'B2')

book.save(excel_dir / '○○期事故データ.xlsx')    